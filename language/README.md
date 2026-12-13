# Language Files

This folder contains the Qt/PySide6 translation files used for Chinese/English/German switching.

Files:

- `app_zh_CN.ts`: Chinese translation source file, edit this with Qt Linguist.
- `app_en_US.ts`: English translation source file, edit this with Qt Linguist.
- `app_de_DE.ts`: German translation source file, edit this with Qt Linguist.
- `app_zh_CN.qm`: Compiled Chinese translation file loaded by `QTranslator`.
- `app_en_US.qm`: Compiled English translation file loaded by `QTranslator`.
- `app_de_DE.qm`: Compiled German translation file loaded by `QTranslator`.
- `update_translations.ps1`: Regenerates `.ts` files from the UI/source files and recompiles `.qm` files.

Typical workflow:

1. Run `update_translations.ps1` after UI text changes.
2. Open the `.ts` files with Qt Linguist.
3. Fill or update translations.
4. Run `update_translations.ps1` again to regenerate `.qm` files.

Example runtime loading:

```python
translator = QTranslator()
translator.load("language/app_zh_CN.qm")
QCoreApplication.instance().installTranslator(translator)
self.retranslateUi(self)
```
