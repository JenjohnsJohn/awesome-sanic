# Awesome Sanic

Handle repeated query values in a search endpoint.

## Decision

Compare request.args.get("tag") with request.args.getlist("tag"). Collect all tags before removing duplicates so a search for tag=red&tag=blue keeps both filters. Test the returned JSON array using the Sanic test client.

## Reading path

1. [Inspect query parameters](https://sanic.dev/en/guide/basics/request.html)
2. [Choose a JSON response](https://sanic.dev/en/guide/basics/response.html)
3. [Run an in-process request](https://sanic.dev/en/guide/best-practices/testing.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def tags(values):
    return list(dict.fromkeys(v for v in values if v))

assert tags(["red", "blue", "red"]) == ["red", "blue"]
assert tags([""]) == []
assert tags([]) == []
```

## Limitations

The input is already decoded. Case and whitespace are significant in this example. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
