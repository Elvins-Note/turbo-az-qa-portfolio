# API Testing — Postman Portfolio Exercise

This project demonstrates basic API testing with Postman using the public [JSONPlaceholder](https://jsonplaceholder.typicode.com/) demo API.

## Included collection

Import [postman_collection.json](postman_collection.json) into Postman. The collection contains safe, read-only GET requests:

1. **Get post by ID** — checks HTTP 200, JSON response, and required post fields.
2. **Get posts by user** — checks HTTP 200, JSON array response, and that returned posts belong to the requested user.
3. **Get a non-existing post** — checks the demo API's expected empty-object response for an unknown post ID.

All requests use the collection variable `baseUrl`, defaulting to `https://jsonplaceholder.typicode.com`.

## Run the collection

1. Open Postman.
2. Select **Import** and choose `postman_collection.json`.
3. Open the imported collection.
4. Run it with the Collection Runner, or send each request individually.
5. Review the test results in Postman.
6. Save genuine screenshots or export the run report only after executing the collection yourself.

## Example Postman assertions

```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response is JSON", function () {
    pm.response.to.be.json;
});

pm.test("Response contains a post title", function () {
    const body = pm.response.json();
    pm.expect(body).to.have.property("title");
});
```

## Scope and limitations

- Uses non-destructive GET requests against a public demo API.
- Demonstrates status-code, response-format, field, and data checks.
- Does not test authentication, authorization, destructive operations, rate limits, or production systems.
- The collection is a practice example; no execution result is claimed in this repository until the collection has actually been run.

## Next improvement

After running the collection, add a short execution report with the date, Postman version, request results, and genuine evidence. Do not mark unexecuted tests as passed.
