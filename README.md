# Store screenshots for an Expo release

[Open an editable three-screen example in ShipFrames](https://shipframes.app/editor?sample=jetlagged&utm_source=github&utm_medium=example&utm_campaign=expo_store_assets). Change a headline or replace a screen with your own capture.

## Try it on one screenshot

1. Capture the screen that demonstrates the main job your app does.
2. [Open a blank ShipFrames project and add that screenshot](https://shipframes.app/editor?utm_source=github&utm_medium=example&utm_campaign=expo_own_screen). Give it one short headline describing the outcome.
3. Zoom out until it looks like a store thumbnail. Ask someone who hasn't used the app what they think it does. Rework just the first frame if their answer misses the point.
4. Use the export sizes for the stores you're targeting, then package the finished PNGs with the script below if you manage listing assets with fastlane.

## Package for fastlane

EAS Submit handles the build submission. Screenshots are a separate part of the store listing. This standalone Python 3 script packages finished portrait PNGs into the screenshot directories used by fastlane deliver and supply. It runs locally without Expo credentials.

1. Place your finished iPhone PNGs under `store-assets/ios/` and Android phone PNGs under `store-assets/android/`. Either platform can be omitted. Name them in display order, for example `01-home.png`.
2. Run `python3 pack.py --locale en-US` from the root of your Expo project with the script alongside it.
3. Inspect `unzip -l store-assets.zip`. Extract into your release workspace and review the images before uploading. Use the locale supported by your store listing.

The script checks portrait orientation and the PNG header. Choose the pixel dimensions for your device slot before packaging. [Free browser resizer](https://shipframes.app/tools/screenshot-resizer?utm_source=github&utm_medium=example&utm_campaign=expo_store_assets).

## Türkçe

Expo projenin mağaza görsellerini tek ZIP içinde hazırla. iPhone PNG dosyalarını `store-assets/ios/`, Android dosyalarını `store-assets/android/` altına koy. Türkiye mağaza sayfan için `python3 pack.py --locale tr-TR` çalıştır. ZIP içeriğini `unzip -l store-assets.zip` ile kontrol edebilirsin.

[Expo submission guide](https://docs.expo.dev/submit/ios/) · [fastlane deliver](https://docs.fastlane.tools/actions/deliver/) · [fastlane supply](https://docs.fastlane.tools/actions/supply/)
