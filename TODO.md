# TODO for Fixing Test Route 404 Error and Test Failures

- Refactor the resource registration (api.add_resource) calls into a separate function.
- Modify `server/app.py` to call this new function after `api.init_app(app)`.
- Modify `server/testing/conftest.py` to call the same resource registration function after `api.init_app(app)` in the `test_client` fixture.
- Rerun the test suite to ensure the 404 error for '/episodes' endpoint is resolved.
- Confirm all tests run successfully.
- If tests pass, task complete; otherwise, investigate further errors.
