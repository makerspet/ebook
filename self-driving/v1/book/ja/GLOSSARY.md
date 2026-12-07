# Japanese edition: glossary

Every translator of the Japanese edition (`book/ja/`) reads this first, together with
`book/i18n/TRANSLATION.md`, and uses these terms consistently.

## Style

- です/ます調. Steps are short polite imperatives: 「接続します」「〜を開いてください」. Prefer the plain
  「〜します」 form for numbered steps and 「〜してください」 where the English stresses an instruction.
- The author speaks in first person: 「私」.
- Japanese punctuation in prose: 、。（）「」：. Keep ASCII in commands, code, paths, URLs, topic and
  parameter names, and inside on-screen labels (**Tools → Serial Monitor**).
- No space between Japanese text and half-width words or numbers (「ESP32を接続します」「ROS 2の」),
  except before units, which stay as in the English: 120 mm, 2.4 GHz, 5 min.
- Katakana: write the trailing long vowel (モーター, エンコーダー, サーバー, ドライバー, パラメーター,
  コンピューター, フォルダー, ユーザー).
- Numbers, decimal points and versions stay as in the English (0.25 m, 2.0.17).
- Cross references in prose: 「第3章」「付録B」 (no space). Chapter and appendix HEADINGS keep the
  required build format: `# 3. ...`, `# 付録 B. ...` (space before the letter).
- Quoting on-screen English text or a section name from a web page: 「Download Files for 3D Printing」.

## Terms

| English | 日本語 |
|---|---|
| Build, Program a Self-Driving Robot (book) | 自律走行ロボットを作ってプログラムしよう |
| self-driving robot | 自律走行ロボット |
| self-drive / drive itself | 自律走行する / 自分で走る |
| build pack / kit | 組み立てキット / キット |
| board (PCB) / driver board | ボード / ドライバーボード |
| dev kit module (ESP32) | 開発ボード（モジュール） |
| screw terminal | ネジ式端子台 |
| base plate / base | ベースプレート / ベース |
| board posts / LiDAR posts | ボード用支柱 / LiDAR用支柱 |
| caster roller / caster mounts | キャスターローラー / キャスターマウント |
| motor clamp | モータークランプ |
| wheel / tire | ホイール / タイヤ |
| LiDAR skirt | LiDARスカート |
| battery case / AA batteries | 電池ボックス / 単3電池 |
| alkaline batteries | アルカリ電池 |
| battery holder backstop / wider LiDAR skirt | 電池ホルダー用ストッパー / 幅の広いLiDARスカート |
| 18650 cells / rechargeable cells | 18650セル / 充電式セル |
| power switch | 電源スイッチ |
| countersunk / hex button screws | 皿ネジ / 六角穴付きボタンボルト |
| wire stripper | ワイヤーストリッパー |
| gear motor | ギアモーター |
| firmware / sketch / sketch data | ファームウェア / スケッチ / スケッチデータ |
| upload (to the ESP32) / flash | 書き込む（書き込み） |
| compile | コンパイルする |
| Serial Monitor | Serial Monitor（シリアルモニター） |
| COM port / serial port | COMポート / シリアルポート |
| board package (Arduino) | ボードパッケージ |
| container (Docker) / image | コンテナ / イメージ |
| shell / terminal / pane | シェル / ターミナル / ペイン |
| X server | Xサーバー |
| teleoperation / teleop | 遠隔操作（テレオペ） |
| map / mapping | 地図（マップ） / 地図作成（マッピング） |
| frontier exploration | フロンティア探索 |
| navigation / navigate | ナビゲーション / ナビゲートする |
| localization | 自己位置推定 |
| obstacle | 障害物 |
| goal (Nav2) | ゴール |
| simulation / simulated robot | シミュレーション / シミュレーション上のロボット |
| troubleshooting | トラブルシューティング |
| FAQ | FAQ（よくある質問） |
| bring-up / bring up the robot | 立ち上げ / ロボットを立ち上げる |
| encoder | エンコーダー |
| AP mode / hotspot | APモード / アクセスポイント |
| WiFi settings / WiFi configuration mode | WiFi設定 / WiFi設定モード |
| activity LED | 動作LED |
| reset (EN) button / BOOT button | リセット（EN）ボタン / BOOTボタン |
| node / topic / parameter / launch file / package | ノード / トピック / パラメーター / launchファイル / パッケージ |
| scan (LiDAR) | スキャン |
| install / set up | インストールする / セットアップする |
| LED codes (blink patterns) | LEDの表示 |
| command cheat sheet | コマンド早見表 |
| virtual machine (VM) | 仮想マシン（VM） |
| open source | オープンソース |
| support forum | サポートフォーラム |
| build notes / build guide | 組み立てノート / 組み立てガイド |
| video course | 動画講座 |
| AI assistant | AIアシスタント |
| slicer / seam position | スライサー / シーム位置 |
| filament | フィラメント |
| print files | 印刷用ファイル |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC, Docker, WSL2, Arduino IDE, PowerShell | unchanged |
| Chapter 3 / Appendix B (cross reference) | 第3章 / 付録B |
| `Video:` line | `動画（英語）：` |
| `Companion article:` line | `関連記事（英語）：` |
| "Since the video was recorded" (callout title) | "動画の収録後に変わった点" |
| "Question for Ilia" (draft title) | "Iliaへの質問" |
| Happy building! | 楽しい工作を！ |

## Chapter and appendix titles

Use these exactly in headings, the preface table and cross references.

| File | Heading |
|---|---|
| 00-preface.md | `# この本について` |
| 01-assembly.md | `# 1. ロボットを組み立てる` |
| 02-windows-software.md | `# 2. Windows PCにソフトウェアをセットアップする` |
| 03-bring-up.md | `# 3. ファームウェアを書き込んでロボットを立ち上げる` |
| 04-manual-mapping.md | `# 4. ロボットを操縦して地図を作る` |
| 05-self-driving.md | `# 5. ロボットに自分で探索・走行させる` |
| 06-simulation.md | `# 6. シミュレーションで練習する（ロボット不要）` |
| 07-programming.md | `# 7. ロボットをプログラムする` |
| 08-ubuntu.md | `# 8. Ubuntu PCを使う場合` |
| 09-appendix-a-ubuntu-vm.md | `# 付録 A. Windowsの仮想マシンでUbuntuを動かす` |
| 10-appendix-b-troubleshooting.md | `# 付録 B. トラブルシューティングとFAQ` |
| 11-appendix-c-reference.md | `# 付録 C. クイックリファレンス` |
| 12-appendix-d-3d-printing.md | `# 付録 D. ロボットの部品を3Dプリントする` |
