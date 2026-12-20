# Cinematic_Slideshow
- A slideshow application with cinematic effects
<img width="640" height="360" alt="sample_clip_hd" src="https://github.com/user-attachments/assets/d4946ae4-3a2d-45f9-890b-26d04e48a5e6" />

### Installation
- It operates as a standalone application（スタンドアローンで動作します）
- Works on Windows 11（Windows11で動作します）

### Usage（使い方）
#### Basic Usage（基本的な使い方）
- Launch the Application（アプリケーションを起動）
- Add a folder containing images using "Image Folder"（「画像フォルダ」で画像が保存されているフォルダを追加）
- Start the slideshow with the "OK" button（「OK」ボタンでスライドショー開始）

#### Profile Function（プロファイル機能）
- Save multiple settings as "profiles"（複数の設定を「プロファイル」として保存可能）
- Switch between settings depending on your needs（用途に応じて設定を切り替え）

#### Create Shortcuts（ショートカット作成）
- Create a Windows shortcut that launches with a specific profile（特定のプロファイルで起動するWindowsショートカットを作成可能）
- Use the --setting argument to access the settings screen（引数を--settingにすれば、設定画面を呼び出し）

#### Settings（設定項目）
- Display settings: Full screen / Window（表示設定: 全画面 / ウインドウ）
- Ken Burns Effect: Cinematic pan-and-zoom effect（Ken Burns効果: 映画的なパン＆ズーム効果）
- Transition Effect: Image transition effect（切替エフェクト: 画像間の切り替え演出）
- Display Method: Pan-and-Scan / Letterbox（表示方法: パン＆スキャン / レターボックス）
- Display Time: Display time for each image (1-60 seconds)（表示時間: 各画像の表示時間（1-60秒））
- File Name Display: Set the image file name display（ファイル名表示: 画像ファイル名の表示設定）
- Language: Japanese, English, Simplified Chinese, Traditional Chinese, Korean, Spanish, French, German, Portuguese, Italian（日本語、英語、簡体字中国語、繁体字中国語、韓国語、スペイン語、フランス語、ドイツ語、ポルトガル語、イタリア語）

### Controls（操作方法）
#### Keyboard（キーボード）
- Space: Pause（一時停止）/Resume（再開）
- Esc: Exit（終了）

#### Mouse（マウス）
- Right-click（右クリック）: Display context menu（コンテキストメニュー表示）
- Drag in fullscreen mode（全画面モードでドラッグ）: Drag the slideshow onto another monitor and release to move it there, still in fullscreen（別のモニターへドラッグして離すと、全画面のままそのモニターへ移動します）
- Drag in window mode with the "Frame only" / "No frame" window frame style（ウィンドウモードで「枠のみ」/「枠なし」の場合のドラッグ）: Drag anywhere on the slideshow to move the window, and drag an edge or corner to resize it（スライドのどこをドラッグしてもウィンドウを移動でき、端や角のドラッグでサイズ変更できます）

### Supported Formats（対応フォーマット）
- JPEG, PNG, BMP, GIF, WebP, TIFF, ICO, SVG, AVIF, JPEG2000

### Tips（ヒント）
- If proper scaling is not achieved in a multi-monitor environment with different scaling settings, try setting "System (Enhanced)" under "Override high DPI scaling behavior" in the application's compatibility settings.（スケーリングの異なるマルチモニター環境で適切なスケーリングが得られない場合は、アプリケーションの互換性設定にある「高DPI設定の変更」で「システム（拡張）」をお試しください）
- About once a day, the application checks GitHub for the latest release and, if a newer version is available, notifies you through the system tray and the Info tab. It does not download or install updates automatically, and sends no profile or image information; GitHub receives only the ordinary network request.（1日1回程度、GitHubの最新リリースを確認し、新しいバージョンがあればシステムトレイと情報タブでお知らせします。更新の自動ダウンロードやインストールは行わず、プロファイルや画像の情報も送信しません。GitHubへ送られるのは通常のネットワークリクエストのみです）

### Known Issues（既知の問題）
- Black bars may temporarily appear when using the Ken Burns effect.（Ken Burns効果中に一時的に黒帯が表示される場合があります）
- It works reliably even with large numbers of images, but the initial load may take a long time.（大量の画像でも安定動作しますが、初回読み込み時に時間がかかる場合があります）

### License（ライセンス）
- GPL v3 License - See the LICENSE file for details.（詳細はLICENSEファイルを参照）

### Author（作者）
- sitarj and lucy
