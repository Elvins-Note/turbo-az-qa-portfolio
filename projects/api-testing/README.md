# API Testing Portfolio Exercise

Use a public demo API or an environment you own/control. Do not send destructive requests to third-party production APIs.

## Example Postman tests

```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response is JSON", function () {
    pm.response.to.be.json;
});

pm.test("Response time is under 2 seconds", function () {
    pm.expect(pm.response.responseTime).to.be.below(2000);
});
```

Additional checks: required JSON fields and data types, invalid IDs, missing parameters, and expected error responses. Export a collection and attach evidence only after running the tests yourself.
