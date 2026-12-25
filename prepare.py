import sys, os, shutil, glob
if sys.argv[1] == 'web':
    os.makedirs('www', exist_ok=True)
    for f in ['index.html','manifest.webmanifest','sw.js','icon-192.png','icon-512.png','apple-touch-icon.png']:
        if os.path.exists(f): shutil.copy(f, 'www/')
        elif f == 'index.html': sys.exit('index.html absent de la racine du depot')
else:
    main = 'android/app/src/main'
    java = main + '/java/fr/azzura/barometre/'
    shutil.copy('AzzuraBordPlugin.java', java)
    shutil.copy('MainActivity.java', java)
    m = main + '/AndroidManifest.xml'
    s = open(m).read().replace('<application', '<uses-permission android:name="android.permission.VIBRATE" />\n    <application', 1)
    open(m, 'w').write(s)
    # icone de lancement
    shutil.rmtree(main + '/res/mipmap-anydpi-v26', ignore_errors=True)
    for f in glob.glob(main + '/res/mipmap-*/ic_launcher*.png'):
        shutil.copy('icon-512.png', f)
