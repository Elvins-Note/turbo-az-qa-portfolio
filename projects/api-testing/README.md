# API Testing — Postman Portfolio Exercise

This project demonstrates API testing with Postman using the public [JSONPlaceholder](https://jsonplaceholder.typicode.com/) demo API.

## Included collection

Import [postman_collection.json](postman_collection.json) into Postman. The collection contains three safe, read-only GET requests:

1. **Get post by ID** — checks HTTP 200, JSON response content type, and required post fields for post ID 1.
2. **Get posts by user** — checks HTTP 200, that the response is a JSON array, and that every returned post belongs to user ID 1.
3. **Get non-existing post** — checks HTTP 404 for an unknown post ID and verifies that the response is an empty JSON object.

All requests use the collection variable `baseUrl`, defaulting to `https://jsonplaceholder.typicode.com`.

## Verified execution results

The collection was run in Postman. All eight assertions passed:

| Request | Assertions passed |
| --- | ---: |
| Get post by ID | 3/3 |
| Get posts by user | 3/3 |
| Get non-existing post | 2/2 |
| **Total** | **8/8** |

For the non-existing post request, HTTP **404** is the expected API response. The Postman test passes because the test correctly verifies that status code and the empty JSON object response.

## Run the collection

1. Open Postman.
2. Select **Import** and choose `postman_collection.json`.
3. Open the imported collection.
4. Run it with the Collection Runner, or send each request individually.
5. Review the test results in Postman.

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
- Demonstrates status-code, response-format, required-field, and response-data validation.
- Does not test authentication, authorization, destructive operations, rate limits, or production systems.
- Results reflect this practice run against JSONPlaceholder; they are not a guarantee of production API behavior.

## Postman execution evidence

The following screenshots show the Postman request executions and their test results.

![Postman execution screenshot 1](12.png)

![Postman execution screenshot 2](13.png)

![Postman execution screenshot 3](14.png)
