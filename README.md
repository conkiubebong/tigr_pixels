# tigr_pixels

Image-plane operations written in Tigr: an RGB color matrix, a 3x3 grayscale filter, exact area downscaling, rectangle cropping, source-over compositing and a red/blue swap. No external dependencies.

## Install

There is no release yet, so `daomai install` does not apply. Clone the repository and add the checkout to the import path:

```sh
git clone https://github.com/conkiubebong/tigr_pixels.git
daomai run --path tigr_pixels your_program.tg
```

Copying the `pixels/` directory into the consumer's `modules/` directory also works. See [requirements](pixels/docs/build-and-test.md#requirements) for the compiler versions.

## Quick start

```tigr
from pixels import rgba8_matrix

def main() -> None:
    identity: list[int] = [256, 0, 0, 0, 0, 256, 0, 0, 0, 0, 256, 0]
    result: list[int] = rgba8_matrix([0xff4080c0], 1, 1, 1, identity)
    print(result[0] == 0xff4080c0)    # True

main()
```

## Imports

Everything comes from one import, `pixels`.

| Task | Functions | Page |
|---|---|---|
| Color matrix, 3x3 filter | `rgba8_matrix`, `gray8_filter3` | [Color and filters](pixels/docs/color-and-filters.md) |
| Linear and Lanczos4 resize, Gaussian blur, affine warp, polygon mask, masked paste (unreleased) | `resize_linear`, `resize_lanczos4`, `gaussian_blur`, `warp_affine`, `fill_polygon`, `blend_masked_at` | [Resampling, blur, warp and masks](pixels/docs/filters-and-warp.md) |
| Area downscaling | `resize_area`, `resize_area_into`, `gray8_resize_area`, `gray8_resize_area_into` | [Resizing](pixels/docs/resize.md) |
| Cropping, channel swap | `crop_interleaved`, `crop_interleaved_into`, `rgba8_crop`, `rgba8_crop_into`, `rgba8_swap_rb_in_place` | [Cropping and channel swap](pixels/docs/crop-and-channels.md) |
| Compositing | `rgba8_over_in_place`, `rgba_over_at` | [Compositing](pixels/docs/compositing.md) |

Full index: [pixels/docs/README.md](pixels/docs/README.md). Licence: [MIT](pixels/LICENSE-MIT) or [Apache-2.0](pixels/LICENSE-APACHE), at your option.
