# Write your own Apache NiFi 2 processor in Python

Files and steps for the FutureX Skills video. Tested on Apache NiFi 2.13.0. Free to use.

`UppercaseOrders.py` is the complete processor from the video. Copy it into NiFi's `python/extensions` folder after enabling Python in `nifi.properties` (steps below), then restart NiFi.


You write one small Python file, and NiFi shows it as a processor: **UppercaseOrders**. It writes the content of a FlowFile
in capital letters and adds the attribute `python.processed = true`.

## Before you start
1. Switch Python on: open `conf/nifi.properties`, find `#nifi.python.command=python3`, and delete the `#`.
   You need Python 3 on your computer (tested with 3.9).
2. Copy `UppercaseOrders.py` into the `python/extensions` folder of your NiFi.
3. Restart NiFi: `bin/nifi.sh restart` (Windows: `bin\nifi.cmd stop`, then `bin\nifi.cmd start`).

## Steps
1. New process group **Python Processor**, open it.
2. Add **GenerateFlowFile**, name it `Store Orders Sample`. Custom Text:
   ```
   order_id,store,country,product,qty,price
   1001,Downtown,US,Coffee Beans,2,12.50
   1002,Harbor,US,Green Tea,1,6.75
   ```
3. Add Processor, type `python`, pick **UppercaseOrders**. If it isn't there, NiFi hasn't loaded the file: check the three
   steps above.
4. Relationships of UppercaseOrders: uncheck **terminate** for `original`.
5. Connect: Store Orders Sample -> UppercaseOrders (`success`). UppercaseOrders -> one funnel, three times: `success`,
   `original`, `failure`.
6. Run Store Orders Sample once, then start UppercaseOrders. Result: In 1, Out 2 (success 1, original 1, failure 0).
7. List the `success` queue: attribute `python.processed = true`. View content, and pick **csv** in the View list: everything is
   in capital letters. Compare it with the `original` queue.

## Good to know
- It can take a few seconds until the processor is ready the first time. NiFi prepares Python for it.
- The viewer shows hex because the FlowFile has no `mime.type` attribute. Pick csv or text.

## Try it yourself
1. Change the code so it writes small letters (`text.lower()`), and set the version to `0.0.2`. Restart NiFi.
2. Add one more attribute, for example the number of lines: `'line.count': str(len(text.splitlines()))`.
3. Send something that isn't text, like a picture. Does it go to `failure`?
