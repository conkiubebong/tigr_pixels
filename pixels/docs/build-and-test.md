# Build and test

## Requirements

- x64: DaoMai 0.2.4 or newer.
- Native ARM64 and ARMv7 builds need the buffer operations from Tigr commit `5b61942` or a later compiler build.

The module has no external dependencies.

## Tests

Run these from the repository root:

```sh
daomai run --path . tests/pixels_test.tg
daomai run --path . tests/rgba_test.tg
daomai run --path . tests/area_test.tg
daomai run --path . tests/crop_test.tg
daomai run --path . tests/composite_test.tg
```

Two further checks compare compiled drivers against independent Python implementations. They need Python 3.9 or newer and no packages:

```sh
mkdir out    # daomai build does not create the output directory
daomai build --path . tests/transform_driver.tg -o out/transform_driver.exe
python tests/check_transforms.py out/transform_driver.exe
daomai build --path . tests/over_driver.tg -o out/over_driver.exe
python tests/check_over.py out/over_driver.exe
```

- `check_transforms.py` covers area resizing and cropping: both depths, all channel counts, noninteger ratios, padding, short storage and in-place operations.
- `check_over.py` covers positioned compositing: both depths, clipping, padding, aliased inputs and invalid planes.
