# Debug an Apache NiFi pipeline with Data Provenance: find, fix and replay

Flow and data files for the FutureX Skills hands-on lab video. Tested on Apache NiFi 2.13.0 in December 2026. Free to use.

## What and why
Two files go in, nothing comes out, and every processor is green. **Data Provenance** shows what each processor really
saw: the attributes, the content and the relationship each FlowFile took. You find the first wrong step, fix it, and
**replay** the FlowFile from that step, without copying the source files again. The flow has a mistake in it on purpose.

## Files in this folder
- `flow.json`: the process group `028-debugging-with-provenance`, bug included (import: drag a Process Group onto the
  canvas → upload icon next to Name)
- `orders_east_store1.csv`, `orders_west_store2.csv`: the two input files (2 and 3 orders)

## Before you start
Create the folder `/tmp/nifi-labs/028/in` and copy the two CSV files into it (on Windows, use your own paths and change
them in Read Order Files and Write by Region).

## Build it (or import flow.json)
1. Process Group `028-debugging-with-provenance`.
2. **GetFile** `Read Order Files`: Input Directory `/tmp/nifi-labs/028/in`.
3. **UpdateAttribute** `Set Region`: `region` = `${filename:substringBefore('_')}`  ← the bug
4. **RouteOnAttribute** `Route by Region`: `east` = `${region:equals('east')}`, `west` = `${region:equals('west')}`.
5. **PutFile** `Write by Region`: Directory `/tmp/nifi-labs/028/out/${region}`, Conflict Resolution `replace`,
   auto-terminate `success` and `failure`.
6. **LogMessage** `Log Unmatched`: Log Level `warn`, Log Message `No region for ${filename} (region=${region})`,
   auto-terminate `success`.
7. Connect: Read Order Files → Set Region → Route by Region (`success`); Route by Region → Write by Region (`east`,
   `west`); Route by Region → Log Unmatched (`unmatched`).

## Run, find the bug, fix, replay
1. Start the group. The `out` folder stays empty, and Log Unmatched shows a warning:
   `No region for orders_east_store1.csv (region=orders)`.
2. Right-click **Set Region** → **View Data Provenance**. Open an `ATTRIBUTES_MODIFIED` event → **Attributes**:
   `filename` = `orders_east_store1.csv`, `region` = `orders`. The expression takes the text *before* the first `_`.
3. Stop the group. Fix Set Region: `region` = `${filename:substringAfter('_'):substringBefore('_')}`
   (everything after the first underscore, `east_store1.csv`, then the text before the next one: `east`).
4. In the provenance list, open the same events and click **Replay**. NiFi puts a copy of each FlowFile, as it was
   before Set Region, back into Set Region's incoming queue (2 FlowFiles queued, two `REPLAY` events).
5. Start Set Region, Route by Region and Write by Region. Result: `out/east/orders_east_store1.csv` and
   `out/west/orders_west_store2.csv`, all queues 0.

## Try it yourself
- Break Route by Region instead: `east` = `${region:equals('East')}`. Copy the east file into the input folder again,
  then use provenance on Route by Region: the ROUTE event now shows **Relationship: unmatched** (`equals` is case
  sensitive). Change it back to `east` and replay the event.
- The shortcut: right-click a processor → **Replay Last Event**. Try it with Set Region.
- Try to replay an event of **Read Order Files**: NiFi answers *Cannot replay data from Provenance Event*. Replay needs a
  queue in front of the processor, so the first processor of a flow cannot replay.

More: https://futurexskills.com
