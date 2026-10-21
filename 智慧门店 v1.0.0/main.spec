# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(['main.py'],
             pathex=[],
             binaries=[],
             datas=[('E:\\\\PycharmProjects\\\\智能门店\\\\build', 'build'), ('E:\\\\PycharmProjects\\\\智能门店\\\\pkl', 'pkl'), ('E:\\\\PycharmProjects\\\\智能门店\\\\src', 'src'), ('E:\\\\PycharmProjects\\\\智能门店\\\\ui', 'ui'), ('E:\\\\PycharmProjects\\\\智能门店\\\\api.py', 'api.py'), ('E:\\\\PycharmProjects\\\\智能门店\\\\main.py', 'main.py'), ('E:\\\\PycharmProjects\\\\智能门店\\\\main.spec', 'main.spec')],
             hiddenimports=[],
             hookspath=[],
             hooksconfig={},
             runtime_hooks=[],
             excludes=[],
             win_no_prefer_redirects=False,
             win_private_assemblies=False,
             cipher=block_cipher,
             noarchive=False)
pyz = PYZ(a.pure, a.zipped_data,
             cipher=block_cipher)

exe = EXE(pyz,
          a.scripts,
          a.binaries,
          a.zipfiles,
          a.datas,  
          [],
          name='main',
          debug=False,
          bootloader_ignore_signals=False,
          strip=False,
          upx=True,
          upx_exclude=[],
          runtime_tmpdir=None,
          console=True,
          disable_windowed_traceback=False,
          target_arch=None,
          codesign_identity=None,
          entitlements_file=None )
