set -e
cd "$(dirname "$0")"; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
J=/usr/lib/android-sdk/platforms/android-23/android.jar
python3 merge_kapak.py; python3 build_content.py
rm -rf out; mkdir -p out/c
aapt package -f -m -J out -M AndroidManifest.xml -S res -A assets -I $J -F out/u.apk
javac -nowarn -source 8 -target 8 -bootclasspath $J -d out/c java/com/yusuf/kardiyonotlarim/*.java 2>&1 | grep -v warning || true
dalvik-exchange --dex --min-sdk-version=24 --output=out/classes.dex out/c
(cd out && aapt add u.apk classes.dex >/dev/null)
[ -f anahtar.jks ] || keytool -genkeypair -keystore anahtar.jks -alias notlarim -storepass kardiyonot -keypass kardiyonot -keyalg RSA -keysize 2048 -validity 20000 -dname "CN=Kardiyoloji Notlarim"
zipalign -f 4 out/u.apk out/a.apk
apksigner sign --ks anahtar.jks --ks-pass pass:kardiyonot --min-sdk-version 24 --out Kardiyoloji-Notlarim.apk out/a.apk
apksigner verify --verbose Kardiyoloji-Notlarim.apk | head -5; ls -l Kardiyoloji-Notlarim.apk
