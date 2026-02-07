# protobuf-py314-repro

Minimal reproduction for `protobuf` 4.x failing on Python 3.14 with:

```
TypeError: Metaclasses with custom tp_new are not supported.
```

## Reproduction

```bash
uv run --python 3.14 python -c "from google.protobuf import descriptor"
```

## Expected

Import succeeds (as it does on Python 3.13).

## Actual

```
TypeError: Metaclasses with custom tp_new are not supported.
```

The error originates from `google.protobuf.internal.api_implementation` trying to import `google._upb._message`, which uses a metaclass with custom `tp_new` that Python 3.14 no longer allows.

## Versions

- **Fails**: `protobuf>=4.24,<5` on Python 3.14
- **Works**: `protobuf>=4.24,<5` on Python 3.13
- **Works**: `protobuf 5.29.x` on Python 3.14
- **Works**: `protobuf 6.x` on Python 3.14

## CI

See [Actions](../../actions) — Python 3.13 passes, Python 3.14 fails.
