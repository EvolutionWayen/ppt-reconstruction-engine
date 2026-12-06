# Mapping planner fixtures

`mapping-request.json` is an illustrative request. Before a real exporter is connected, populate `environment.supported_features` from the actual writer/version and its verified feature tests.

Example:

```bash
python validators/powerpoint_mapping.py examples/mapping-v1/mapping-request.json --output /tmp/mapping-plan.json
```

A blocked plan is an intentional result when capabilities are not declared. The resolver must not assume that an exporter supports a feature merely because PresentationML has a corresponding construct.
