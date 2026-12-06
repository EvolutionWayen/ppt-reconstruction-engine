# PPTX Compiler MVP fixture

`demo-document.json` is a self-contained Design Object Model V2 document used to compile one slide containing an editable background shape, two editable text boxes and a native connector.

Run:

```bash
python -m pip install python-pptx lxml
python -m pptx_compiler.cli examples/pptx-mvp/demo-document.json /tmp/compiler-demo.pptx
python validators/pptx_package.py /tmp/compiler-demo.pptx
```

The package inspector verifies ZIP/package parts and object counts/order. It does not open PowerPoint, test edit-resave behavior, or compare rendered pixels.
