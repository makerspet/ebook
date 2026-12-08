# Hindi edition: glossary

Read `../i18n/TRANSLATION.md` first. This file is the single source of terms for `hi/`.

## Language and voice

- Everyday technical Hindi, as an Indian engineering teacher or maker writes it: plain Hindi
  sentences with the English technical loanwords people actually use (बोर्ड, मोटर, सेंसर, फ़र्मवेयर,
  कमांड, इंस्टॉल करें). No Sanskritized coinages (not "परिपथ पट्ट", "संचिका", "आदेश").
- Address the reader as **आप**. Steps use the polite imperative: "जोड़ें", "खोलें", "क्लिक करें",
  "इंस्टॉल करें". The author speaks in the first person ("मैं", "मेरा").
- Concise, like the English. Short steps stay short.
- Script choice:
  - Devanagari for common loanwords: बोर्ड, मोटर, सेंसर, केबल, कनेक्टर, पिन, स्क्रू, बैटरी,
    फ़र्मवेयर, स्केच, सॉफ़्टवेयर, फ़ाइल, फ़ोल्डर, कमांड, टर्मिनल, कंटेनर, इमेज, मैप.
  - Latin for acronyms, product, program and brand names: ESP32, LiDAR, LED, USB, PC, WiFi, ROS 2,
    SLAM, Nav2, RViz, Gazebo, Docker, WSL2, Arduino IDE, PowerShell, Windows, Ubuntu, Python,
    PLA, PETG, 3MF, FAQ, AI, Ilia O., Maker's Pet.
  - On-screen labels stay English and bold (**Tools → Serial Monitor**, **Upload**), optionally
    with a short Hindi gloss in parentheses the first time.
- Use the nukta where Hindi tech writing uses it: फ़ (फ़ाइल, फ़र्मवेयर, सॉफ़्टवेयर), ज़ (ज़रूरी);
  chandrabindu in imperatives/plurals: बनाएँ, जाएँ, बैटरियाँ.
- Genders (keep consistent): मोटर, LED, बैटरी, किट, गाइड, फ़ाइल, इमेज — feminine;
  बोर्ड, केबल, कनेक्टर, सेंसर, कंटेनर, मैप, पोर्ट, फ़र्मवेयर, स्केच — masculine.

## Typography

- Sentences in prose end with the danda **।** (not a period), including list items and table cells
  that are full sentences. `?` and `!` stay as they are. Short list items and table cells that are
  phrases (no verb) take no end mark, as in the English.
- No danda inside code, commands, URLs, file names or on-screen labels. A sentence that ends with a
  link or inline code still ends with । after it: "... [makerspet.com/...](...) पर मिलते हैं।"
- After a bold lead-in phrase the English period becomes ।: **रोबोट के पार्ट्स।**
- Western digits (0–9) everywhere, never Devanagari digits. Units, numbers and decimal points stay
  as in the English (0.25 m, 2.4 GHz, 2.0.17, 5 min).
- Straight double quotes "…" for quoted prose and quoted English on-screen text:
  "Download Files for 3D Printing" सेक्शन.
- Colon ":" with no space before it, as in English.

## Recurring lines

| English | हिन्दी |
|---|---|
| `Video: [title](url)` | `वीडियो (अंग्रेज़ी में): [title](url)` |
| `Companion article: [title](url)` | `संबंधित लेख (अंग्रेज़ी में): [title](url)` |
| `!!! update "Since the video was recorded"` | `!!! update "वीडियो रिकॉर्ड होने के बाद से"` |
| `!!! update "Since the video was recorded: X"` | `!!! update "वीडियो रिकॉर्ड होने के बाद से: X"` |
| `!!! draft "Question for Ilia"` | `!!! draft "Ilia से सवाल"` |
| Chapter 3 / Chapters 6 and 7 | अध्याय 3 / अध्याय 6 और 7 ("अध्याय 3 में", "अध्याय 8 देखें") |
| Appendix B | परिशिष्ट B ("परिशिष्ट B देखें"; letter stays Latin) |
| section B.6 | सेक्शन B.6 |
| Happy building! | बनाने का आनंद लें! |
| tip / note / warning (callout words) | सुझाव / नोट / चेतावनी |

## Chapter and appendix titles

Use these exactly as the `# ` heading of each file and in every cross-reference.

| File | English | हिन्दी |
|---|---|---|
| 00-preface.md | About This Book | `# इस पुस्तक के बारे में` |
| 01-assembly.md | 1. Assemble the Robot | `# 1. रोबोट असेंबल करें` |
| 02-windows-software.md | 2. Set Up the Software on a Windows PC | `# 2. Windows PC पर सॉफ़्टवेयर सेट अप करें` |
| 03-bring-up.md | 3. Upload the Firmware and Bring Up the Robot | `# 3. फ़र्मवेयर अपलोड करें और रोबोट को चालू करें` |
| 04-manual-mapping.md | 4. Map Your Place by Driving the Robot | `# 4. रोबोट चलाकर अपनी जगह का मैप बनाएँ` |
| 05-self-driving.md | 5. Let the Robot Explore and Self-Drive | `# 5. रोबोट को खुद एक्सप्लोर करने और चलने दें` |
| 06-simulation.md | 6. Practice in Simulation (No Robot Needed) | `# 6. सिमुलेशन में अभ्यास करें (रोबोट की ज़रूरत नहीं)` |
| 07-programming.md | 7. Program Your Robot | `# 7. अपने रोबोट को प्रोग्राम करें` |
| 08-ubuntu.md | 8. Using an Ubuntu PC Instead | `# 8. Windows की जगह Ubuntu PC का उपयोग करें` |
| 09-appendix-a-ubuntu-vm.md | Appendix A. Run Ubuntu in a Virtual Machine on Windows | `# परिशिष्ट A. Windows पर वर्चुअल मशीन में Ubuntu चलाएँ` |
| 10-appendix-b-troubleshooting.md | Appendix B. Troubleshooting and FAQ | `# परिशिष्ट B. समस्या-निवारण और FAQ` |
| 11-appendix-c-reference.md | Appendix C. Quick Reference | `# परिशिष्ट C. क्विक रेफ़रेंस` |
| 12-appendix-d-3d-printing.md | Appendix D. 3D Print the Robot Parts | `# परिशिष्ट D. रोबोट के पार्ट्स 3D प्रिंट करें` |

The preface table, like the English, shortens chapter 6 to "6. सिमुलेशन में अभ्यास करें".

## Terms (use consistently)

| English | हिन्दी |
|---|---|
| Build, Program a Self-Driving Robot (book) | सेल्फ-ड्राइविंग रोबोट बनाएँ और प्रोग्राम करें |
| self-driving robot | सेल्फ-ड्राइविंग रोबोट |
| self-drive / drive itself / on its own | खुद चलना / खुद चलकर पहुँचना / अपने-आप |
| build pack / kit | बिल्ड पैक / किट (product name stays English in italics) |
| parts (robot parts, plastic parts) | पार्ट्स (रोबोट के पार्ट्स, प्लास्टिक पार्ट्स) |
| assemble / assembly | असेंबल करना / असेंबली |
| board (PCB) / driver board | बोर्ड / ड्राइवर बोर्ड |
| dev kit module (ESP32) | डेव किट मॉड्यूल |
| screw terminal | स्क्रू टर्मिनल |
| base plate / base | बेस प्लेट / बेस |
| board posts / LiDAR posts | बोर्ड पोस्ट / LiDAR पोस्ट |
| caster roller / caster mounts | कैस्टर रोलर / कैस्टर माउंट |
| motor clamp | मोटर क्लैंप |
| wheel / tire | पहिया (पहिये) / टायर |
| LiDAR skirt / wider LiDAR skirt | LiDAR स्कर्ट / चौड़ी LiDAR स्कर्ट |
| battery case / AA batteries | बैटरी केस / AA बैटरियाँ |
| alkaline batteries | अल्कलाइन बैटरियाँ |
| 18650 cells / rechargeable cells | 18650 सेल / रिचार्जेबल सेल |
| battery holder / backstop | बैटरी होल्डर / बैकस्टॉप |
| power switch | पावर स्विच |
| countersunk / hex button screws | काउंटरसंक स्क्रू / हेक्स बटन स्क्रू |
| hex key / hex bit | एलन की (हेक्स की) / हेक्स बिट |
| screwdriver | स्क्रूड्राइवर |
| wire stripper | वायर स्ट्रिपर |
| gear motor / gearbox | गियर मोटर / गियरबॉक्स |
| connector / connector housing | कनेक्टर / कनेक्टर हाउसिंग |
| header / header pin | हेडर / हेडर पिन |
| plug / socket | प्लग / सॉकेट |
| breakout cable | ब्रेकआउट केबल |
| firmware / sketch / sketch data | फ़र्मवेयर / स्केच / स्केच डेटा |
| upload (to the ESP32) | अपलोड करना (अपलोड) |
| flash (the ESP32) | फ़्लैश करना |
| compile | कंपाइल करना |
| Serial Monitor | Serial Monitor (सीरियल मॉनिटर) |
| COM port / serial port | COM पोर्ट / सीरियल पोर्ट |
| board package (Arduino) | बोर्ड पैकेज |
| toolchain | टूलचेन |
| plugin | प्लगइन |
| container (Docker) / image | कंटेनर / इमेज |
| commit a container | कंटेनर को इमेज में कमिट करना (`docker container commit`) |
| shell / terminal / pane | शेल / टर्मिनल / पैनल (pane) |
| X server | X सर्वर |
| teleoperation / teleop | टेलीऑपरेशन / टेलीऑप |
| key (keyboard) | की (कीज़) |
| map / mapping / to map | मैप / मैपिंग / मैप बनाना |
| frontier exploration | फ़्रंटियर एक्सप्लोरेशन |
| explore | एक्सप्लोर करना |
| navigation / navigate | नेविगेशन / नेविगेट करना |
| localization | लोकलाइज़ेशन (रोबोट अपनी स्थिति पहचानता है) |
| obstacle | बाधा |
| goal (Nav2) | लक्ष्य (button label stays **Nav2 Goal**) |
| inflation radius | इन्फ़्लेशन रेडियस (रोबोट बाधाओं से कितनी दूरी रखता है) |
| node / topic / parameter / launch file / package (ROS 2) | नोड / टॉपिक / पैरामीटर / launch फ़ाइल / पैकेज |
| scan (LiDAR) / reading | स्कैन / रीडिंग |
| SLAM, Nav2, ROS 2, RViz, Gazebo, LiDAR, WiFi, PC, Docker, WSL2 | unchanged (Latin) |
| simulation / simulated robot / simulator | सिमुलेशन / सिमुलेटेड रोबोट / सिम्युलेटर |
| troubleshooting | समस्या-निवारण |
| FAQ | FAQ |
| bring-up / bring up the robot | रोबोट चालू करना (bring-up) / रोबोट को चालू करें |
| shut down | बंद करना |
| encoder | एनकोडर |
| AP mode / hotspot | AP मोड / हॉटस्पॉट |
| WiFi settings / WiFi configuration mode | WiFi सेटिंग्स / WiFi कॉन्फ़िगरेशन मोड |
| client isolation | क्लाइंट आइसोलेशन ("client isolation") |
| activity LED / solid on / blink | एक्टिविटी LED / लगातार जलती है / ब्लिंक (ब्लिंक करना) |
| LED codes | LED संकेत |
| reset (EN) button / BOOT button | रीसेट (EN) बटन / BOOT बटन |
| install / set up / launch | इंस्टॉल करना / सेट अप करना (सेटअप) / लॉन्च करना |
| AI assistant | AI असिस्टेंट |
| AI coding assistant | AI कोडिंग असिस्टेंट |
| program names "Face the closest object" / "Follow me" | "सबसे नज़दीकी वस्तु की ओर मुड़ो" / "मेरे पीछे आओ" |
| cheat sheet / quick reference | चीट शीट / क्विक रेफ़रेंस |
| build guide / build notes | बिल्ड गाइड / बिल्ड नोट्स |
| video course | वीडियो कोर्स |
| support forum | सपोर्ट फ़ोरम |
| slicer / seam | स्लाइसर / सीम |
| filament / print files | फ़िलामेंट / प्रिंट फ़ाइलें |
| PLA, PETG, 3MF | unchanged |
| open source | ओपन सोर्स |
| fork (a repo) | फ़ोर्क करना |
| workbench | वर्कबेंच |
| virtual machine (VM) | वर्चुअल मशीन (VM) |
| version (software) / edition (book) | वर्शन / संस्करण |
| tip / warning (in prose) | सुझाव / चेतावनी |
