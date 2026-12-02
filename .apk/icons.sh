#!/bin/sh
# icône du jeu dans tous les dossiers mipmap ; on retire les icônes adaptatives par défaut de Capacitor
set -e
RES=android/app/src/main/res
rm -rf $RES/mipmap-anydpi-v26
for d in mdpi hdpi xhdpi xxhdpi xxxhdpi; do
  cp .apk/icons/ic_launcher-$d.png $RES/mipmap-$d/ic_launcher.png
  cp .apk/icons/ic_launcher-$d.png $RES/mipmap-$d/ic_launcher_round.png
  rm -f $RES/mipmap-$d/ic_launcher_foreground.png
done
