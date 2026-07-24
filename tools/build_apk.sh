# 《落日地平线》APK 打包脚本
# 用法: 在 Git Bash 中运行 bash build_apk.sh

set -e

PROJECT_DIR="d:/桌面/fvn/demo1"
RENPY_DIR="d:/桌面/renpy-8.5.3-sdk"

# 1. 建立不含中文的 junction（新版 Android Gradle Plugin 不允许非 ASCII 路径）
JUNCTION_SDK="d:/renpy-sdk"
JUNCTION_PROJ="d:/fvn2"

if [ ! -d "$JUNCTION_SDK" ]; then
    echo "创建 junction: $JUNCTION_SDK -> $RENPY_DIR"
    cmd //c "mklink /J d:\\renpy-sdk d:\\桌面\\renpy-8.5.3-sdk"
fi

if [ ! -d "$JUNCTION_PROJ" ]; then
    echo "创建 junction: $JUNCTION_PROJ -> d:\\桌面\\fvn"
    cmd //c "mklink /J d:\\fvn2 d:\\桌面\\fvn"
fi

# 2. 确保 keystore alias 是 android（Ren'Py 硬编码要求）
KEYSTORE="$PROJECT_DIR/android.keystore"
ALIAS=$("$JAVA_HOME/bin/keytool" -list -keystore "$KEYSTORE" -storepass android 2>&1 | grep -oP '别名: \K\S+')
if [ "$ALIAS" != "android" ]; then
    echo "重新生成 keystore（alias=android）..."
    "$JAVA_HOME/bin/keytool" -genkeypair -alias android -keyalg RSA -keysize 2048 \
        -keystore "$KEYSTORE" -storepass android -keypass android \
        -dname "CN=SunsetHorizon, OU=dev, O=SunsetHorizon, L=City, ST=State, C=CN" \
        -validity 10000
fi

# 3. 打包
echo "开始打包..."
"$JUNCTION_SDK/renpy.exe" "$JUNCTION_SDK" android_build "$JUNCTION_PROJ/demo1"

# 4. 复制 APK 到项目目录并改名
APK=$(ls -t "$JUNCTION_SDK/rapt/bin/"*.apk 2>/dev/null | head -1)
if [ -n "$APK" ]; then
    VERSION="v1.3"
    cp "$APK" "$PROJECT_DIR/落日地平线-${VERSION}.apk"
    echo ""
    echo "===== 打包完成 ====="
    ls -lh "$PROJECT_DIR/落日地平线-${VERSION}.apk"
else
    echo "构建失败，请检查日志"
    exit 1
fi
