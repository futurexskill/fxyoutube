# Apache NiFi hands-on lab: load JSON into PostgreSQL and handle bad data

Files and steps for the FutureX Skills video. Tested on NiFi 2.13.0 and PostgreSQL 18.7.

## What and why
Controller services do real work here: a **DBCPConnectionPool** keeps database connections
ready, a **JsonTreeReader** turns JSON into records, and **PutDatabaseRecord** writes those records into a table:
no SQL to write, one batch per file.

You will also break it on purpose: a file with one bad row, see what NiFi does with it, fix it, and load it again.

## Before you start
- **PostgreSQL** on localhost (this lab was tested with PostgreSQL 18.7) with a database `store_orders` and a lab user
  that owns it. Using MySQL? See **Using MySQL instead** below.
- Create the table: `psql -h localhost -U <lab user> -d store_orders -f create_table.sql`
  (`store_orders`: order_id INTEGER PRIMARY KEY, order_ts TIMESTAMP, store VARCHAR(50), country CHAR(2),
  product VARCHAR(100), qty INTEGER, price NUMERIC(10,2)).
- **JDBC driver**: the PostgreSQL driver jar from Maven Central (`org.postgresql:postgresql`, tested with 42.7.15) saved
  to `/tmp/nifi-labs/jdbc/postgresql-42.7.15.jar` (any folder works; the path goes into a parameter).
- Folders: `/tmp/nifi-labs/026/in` and `/tmp/nifi-labs/026/failed` (Windows: your own paths).

## Get the flow
Import `flow.json` (drag a Process Group → upload icon next to Name). It brings the parameter context
`json-to-database`. Open it (group right-click → **Parameters**) and type your lab password into **db_password**: it is
a **sensitive** parameter, so its value is never exported and the imported flow has it empty. Then enable the three
controller services.

## Parameters
| Name | Value in the test | Note |
|---|---|---|
| jdbc_url | `jdbc:postgresql://localhost:5432/store_orders` | MySQL: `jdbc:mysql://localhost:3306/store_orders` |
| jdbc_driver_jar | `/tmp/nifi-labs/jdbc/postgresql-42.7.15.jar` | where you saved the driver |
| db_user | your lab user | |
| db_password | **sensitive** | you type it; never in the exported flow |
*Why parameters:* the connection details change between your laptop, test and production; the flow does not.

## Steps
1. Process Group `026-json-to-database`, open it. Attach the parameter context (group right-click → Configure →
   Parameter Context).
2. Controller services (right-click the canvas → **Controller Services** → **+**):
   - **JsonTreeReader** `Orders JSON Reader`: defaults (Schema Access Strategy *Infer Schema*).
   - **StandardDatabaseDialectService** `Database Dialect`: defaults. PutDatabaseRecord's Database
     Type list has the option **Database Dialect Service**; only when you pick it does the processor show
     the *Database Dialect Service* property and use this service to build the SQL. (Optional: the default
     Database Type `Generic` works for this lab too; both were tested on 2.13.0, see step 4.)
   - **DBCPConnectionPool** `Store Orders DB`:
     | Property | Value |
     |---|---|
     | Database Connection URL | `#{jdbc_url}` |
     | Database Driver Class Name | `org.postgresql.Driver` |
     | Database Driver Locations | `#{jdbc_driver_jar}` |
     | Database User | `#{db_user}` |
     | Password | `#{db_password}` (Password Source stays `PASSWORD`) |
     Defaults kept: Max Total Connections 8, Max Wait Time 500 millis.
   Enable all three (lightning icon → Enable): state **Enabled**.
3. **GetFile** `Read Orders JSON`: Input Directory `/tmp/nifi-labs/026/in`, **Polling Interval `5 sec`**.
   *Why:* GetFile's default Polling Interval on 2.13.0 is **30 sec**: a file you drop in right after a listing waits
   up to 30 s. Tested: with 30 s nothing arrived within 24 s; with 5 s files are picked up in a few seconds.
4. **PutDatabaseRecord** `Insert into store_orders`:
   | Property | Value |
   |---|---|
   | Record Reader | Orders JSON Reader |
   | Database Type | `Generic` (default) — or `Database Dialect Service`, then the next row appears |
   | Database Dialect Service | Database Dialect (only shown/used with Database Type `Database Dialect Service`) |
   | Statement Type | INSERT |
   | Database Connection Pooling Service | Store Orders DB |
   | Table Name | store_orders |
   Others default (Translate Field Names `true`, Unmatched Field Behavior *Ignore Unmatched Fields*, Unmatched Column
   Behavior *Fail on Unmatched Columns*, Maximum Batch Size 1000, Rollback On Failure `false`).
   Auto-terminate `success` and `retry` (retry is for temporary connection problems).
5. **LogMessage** `Log Failure` (from `failure`): Log Level `error`, Log Message
   `Not loaded: ${filename}: ${putdatabaserecord.error}`. *Why:* PutDatabaseRecord puts the database's error message
   into the attribute `putdatabaserecord.error`; logging it makes the reason visible in the Bulletin Board.
6. **PutFile** `Write Failed Files`: Directory `/tmp/nifi-labs/026/failed`, Conflict Resolution Strategy `replace`;
   auto-terminate `success`, `failure`. *Why:* a failed file is kept, not lost, so you can fix it and load it again.
7. Connect: Read Orders JSON → (`success`) → Insert into store_orders → (`failure`) → Log Failure → (`success`) → Write Failed Files.

## Run and check (results from the test on NiFi 2.13.0)
Start the group.
1. Copy `orders-batch-1.json` (4 orders) into `in/`. Check:
   `SELECT order_id, store, country, qty, price FROM store_orders ORDER BY order_id;`
   → 6001 Downtown US 2 12.50 · 6002 Harbor US 1 6.75 · 6003 Mall CA 4 3.20 · 6004 Airport UK 3 2.95.
   `order_ts` arrives as a real `timestamp` (`2026-12-11 09:05:00`): the reader inferred a string and PostgreSQL converted it.
2. **Break it:** copy `orders-batch-2-bad.json`. Order 6006 has `"country": "USA"`, but the column is `CHAR(2)`.
   - The table still has **4** rows: not even the two good orders of that file (6005, 6007) were written. The file is
     one batch, one transaction: all or nothing.
   - Bulletin (red square on the processor, and the Bulletin Board): `Failed to put Records to database for
     FlowFile[filename=orders-batch-2-bad.json]. Routing to failure.: java.sql.BatchUpdateException: Batch entry 1 …`
     and from Log Failure: `… ERROR: value too long for type character(2)`.
   - `failed/orders-batch-2-bad.json` is there, unchanged.
3. **Fix it:** correct the row (`"USA"` → `"US"`; that is `orders-batch-2-fixed.json`) and copy it into `in/`.
   → **7** rows, 6005 Web DE · 6006 Web US · 6007 Web IN added.
4. Copy the fixed file in a second time (as `orders-batch-2-again.json`): the primary key stops it
   (`duplicate key value violates unique constraint`), it lands in `failed/`, still 7 rows.

## Try it yourself (all four are shown in the video)
1. **Update existing orders.** Set Statement Type to `UPSERT` and Update Keys to `order_id`. With Database Type
   `Database Dialect Service` the processor turns invalid (UPSERT is not supported there), so set Database Type to
   `PostgreSQL`. Copy `orders-upsert.json` → **8** rows: 6005 now has qty 5, and 6008 (FR) is new.
2. **Stop bad rows before the database.** Put a **QueryRecord** in front of PutDatabaseRecord (reader: the JSON
   reader, writer: a JsonRecordSetWriter, Include Zero Record FlowFiles `false`) and add two queries as properties:
   `valid` = `SELECT * FROM FLOWFILE WHERE CHAR_LENGTH(country) = 2` → PutDatabaseRecord, and
   `bad_country` = `SELECT * FROM FLOWFILE WHERE CHAR_LENGTH(country) <> 2` → Write Failed Files. Copy `orders-batch-3-mixed.json`
   → **9** rows: 6009 (GB) loads, and only 6010 ("USA") lands in `failed/`.
3. **An extra field.** Copy `orders-batch-4-channel.json`, which has an extra field `channel` → **10** rows. It loads
   because *Unmatched Field Behavior* is *Ignore Unmatched Fields*.
4. **Another connection pool.** Use **HikariCPConnectionPool** with the same parameters, click Verify, enable it and
   point PutDatabaseRecord at it. Copy `orders-batch-5-hikari.json` → **11** rows, 6012 added.

## Using MySQL instead
The flow is the same; only the connection changes. The video and the test results above use PostgreSQL; these MySQL
settings have not been run as part of this lab.
| Setting | MySQL value |
|---|---|
| jdbc_url | `jdbc:mysql://localhost:3306/store_orders` |
| Database Driver Class Name | `com.mysql.cj.jdbc.Driver` |
| jdbc_driver_jar | MySQL Connector/J (`com.mysql:mysql-connector-j` on Maven Central) |
| Database Type (for UPSERT) | `MySQL` |
Create the `store_orders` database first, then run `create_table.sql` in it with the `mysql` client.

## Good to know
- The default Database Type `Generic` also works for INSERT. The exported `flow.json` uses `Generic`.
- The connection details are **parameters**, and the password is a **sensitive** parameter.
- GetFile's default Polling Interval is 30 sec.

## Files
`flow.json` (no password inside), `create_table.sql`, `orders-batch-1.json`, `orders-batch-2-bad.json`,
`orders-batch-2-fixed.json`,
`orders-upsert.json`, `orders-batch-3-mixed.json`, `orders-batch-4-channel.json`, `orders-batch-5-hikari.json`.

## Go further
Apache NiFi course on Udemy: https://www.udemy.com/course/apache-nifi-step-by-step-for-absolute-beginners/?referralCode=1F8EFC12F5EB5FC64DA9
