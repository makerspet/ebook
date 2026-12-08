# נספח A. הרצת Ubuntu במכונה וירטואלית ב-Windows

וידאו (באנגלית): [How to set up Ubuntu 22.04 on a Windows PC - using a virtual machine](https://youtu.be/q9uG86FcqVA)
{: .video-link }

!!! note "רק אם WSL2 לא מצליח להתקין"
    אני לא ממליץ על הדרך הזו: מניסיוני, מכונה וירטואלית גורמת ל-ROS 2 לעבוד באיטיות. אם אפשר,
    להשתמש ב-WSL2.

כאן יוצרים מכונה וירטואלית (VM) עם VMware Workstation Player, החינמית לשימוש אישי, ומתקינים בה
Ubuntu 22.04. אחר כך ממשיכים בפרק 8, ומריצים כל פקודה בתוך ה-VM. אפשר להשאיר את Arduino IDE
ב-Windows (פרק 2) במקום להתקין אותו ב-VM.

צריך כ-50 GB של שטח פנוי בדיסק ומספיק RAM כדי לתת ל-VM לפחות 4 GB; עם 16 GB במחשב העבודה
נוחה.

## התקנת VMware Workstation Player

1. להוריד את תוכנת ההתקנה של VMware Workstation ל-Windows. היא חינמית היום לשימוש אישי, חינוכי
   ומסחרי, בלי מפתח רישיון. בסרטון משמשת VMware Player 17.6.3.

    !!! tip "מאיפה להוריד"
        היה לי ניסיון טוב בהורדה מ-TechSpot (לחפש "VMware Workstation TechSpot"). אפשר להוריד
        גם ישירות מ-Broadcom, אבל זה דורש חשבון Broadcom, ומניסיוני זה מסורבל.

2. להריץ את תוכנת ההתקנה, לאשר את הסכם הרישיון וללחוץ על **Next**.
3. בדף **Custom Setup**, להשאיר את תיקיית ברירת המחדל
   (`C:\Program Files (x86)\VMware\VMware Player\`) ואת תיבת הסימון **Add VMware Workstation console tools
   into system PATH**. ללחוץ על **Next**.

    ![הדף Custom Setup.](yt:q9uG86FcqVA@0:36#crop=0.33,0.26,0.34,0.47)

4. בדף **User Experience Settings**, לבחור את אפשרויות העדכון ו-Customer Experience וללחוץ על **Next**.

5. להשאיר את קיצורי הדרך, ללחוץ על **Next** ואז על **Install**.

## הורדת Ubuntu 22.04

1. בזמן ש-VMware מותקנת, לחפש "Ubuntu 22.04 download" כדי להגיע ל-`releases.ubuntu.com/jammy/`
   (22.04.5 LTS בזמן ההקלטה).
2. תחת **Desktop image**, ללחוץ על **64-bit PC (AMD64) desktop image**. קובץ ה-`.iso` שוקל כמה ג'יגה-בייט.

![הורדת אימג' שולחן העבודה ב-64 ביט.](yt:q9uG86FcqVA@0:59)

!!! tip
    להוריד את 22.04, לא את הגרסה החדשה ביותר. תוכנת ה-ROS 2 של הרובוט מוגדרת עבור 22.04.

## יצירת המכונה הווירטואלית

1. להפעיל את VMware Workstation Player וללחוץ על **Create a New Virtual Machine**.

2. לבחור **Installer disc image file (iso)**, ללחוץ על **Browse...** ולבחור את קובץ ה-`.iso` של Ubuntu.
   VMware מזהה "Ubuntu 64-bit 22.04.5" ותשתמש ב-Easy Install. ללחוץ על **Next**.

    ![בחירת אימג' ה-Ubuntu שהורד.](yt:q9uG86FcqVA@1:16#crop=0.175,0.24,0.27,0.5)

3. להזין שם מלא, שם משתמש ב-Ubuntu וסיסמה. ללחוץ על **Next**.

    ![Easy Install Information.](yt:q9uG86FcqVA@1:25#crop=0.175,0.24,0.27,0.5)

4. לתת ל-VM שם, למשל `Ubuntu 22.04`, ולקבוע את **Location** מחוץ ל-OneDrive, למשל
   `C:\Users\<you>\VM\Ubuntu 22.04`. ללחוץ על **Next**.

    ![מתן שם ל-VM ושמירתו מחוץ ל-OneDrive.](yt:q9uG86FcqVA@1:40#crop=0.175,0.24,0.27,0.5)

    !!! warning "לשמור את קובצי ה-VM מחוץ ל-OneDrive"
        מיקום ברירת המחדל הוא `...\OneDrive\Documents\Virtual Machines\`. OneDrive יגבה שוב ושוב
        את קובצי ה-VM העצומים שמשתנים כל הזמן, ויאט את המחשב ואת הרשת.

5. בדף **Specify Disk Capacity**, אני קובע את **Maximum disk size** ל-`50` GB במקום 20 GB המומלצים
   ובוחר **Store virtual disk as a single file**. הקובץ גדל לפי הצורך. ללחוץ על **Next**.

    ![דיסק של 50 GB, קובץ יחיד.](yt:q9uG86FcqVA@1:46#crop=0.175,0.24,0.27,0.5)

6. בדף **Ready to Create Virtual Machine**, ללחוץ על **Customize Hardware...**.
7. לקבוע את **Memory** ואת **Processors**. במחשב שלי יש 16 GB ו-8 ליבות, אז אני נותן ל-VM
   8 GB (8192 MB) ו-4 ליבות. לפחות 4 GB. ללחוץ על **Close**.

    ![8 GB זיכרון ו-4 ליבות מעבד.](yt:q9uG86FcqVA@1:58#crop=0.075,0.08,0.47,0.83)

8. להשאיר את **Power on this virtual machine after creation** מסומן וללחוץ על **Finish**.

    ![סיכום: דיסק של 50 GB, זיכרון 8192 MB, 4 ליבות מעבד.](yt:q9uG86FcqVA@2:01#crop=0.175,0.24,0.27,0.5)

## התקנת Ubuntu ב-VM

ה-VM עולה לתוכנת ההתקנה של Ubuntu.

1. לבחור את פריסת המקלדת וללחוץ על **Continue**.
2. לפעול לפי ההנחיות של תוכנת ההתקנה. ברירות המחדל שלה עובדות; הדיסק שהיא מוחקת הוא הדיסק
   הווירטואלי של ה-VM, לא הכונן של Windows.
3. כשמופיע **Installation Complete**, ללחוץ על **Restart Now**, ואז להתחבר.

!!! warning
    אם Ubuntu מציעה לשדרג ל-24.04, לסרב. תוכנת הרובוט בספר הזה צריכה את 22.04.

## הסרת חומרה מיותרת והגדרת הרשת

1. לכבות את ה-VM: תפריט המערכת (למעלה מימין) > **Power Off / Log Out** > **Power Off...**.
2. אם VMware מציגה רמז **Removable Devices**, ללחוץ על **OK**. כל התקן USB מחובר או ל-Windows או
   ל-VM, לא לשניהם.

3. ב-VMware Workstation Player, ללחוץ לחיצה ימנית על ה-VM `Ubuntu 22.04` ולבחור **Settings...**.

    ![פתיחת ההגדרות של ה-VM.](yt:q9uG86FcqVA@4:30#crop=0.045,0.085,0.46,0.7)

4. לבחור ולהסיר (**Remove**) את השאריות של Easy Install: שני כונני ה-**CD/DVD (SATA)** (קובץ ה-`.iso`
   של Ubuntu ו-`autoinst.iso`) ואת ה-**Floppy** (`autoinst.flp`).

    ![הסרת כונני ה-CD/DVD והתקליטון.](yt:q9uG86FcqVA@4:42#crop=0.04,0.01,0.48,0.85)

5. כדי שה-VM יהיה נגיש מהרשת המקומית, לבחור **Network Adapter** ולשנות את **Network connection**
   מ-**NAT** ל-**Bridged: Connected directly to the physical network**.
   להשאיר את **Replicate physical network connection state** מסומן.

    ![הגדרת חיבור הרשת ל-Bridged.](yt:q9uG86FcqVA@4:52#crop=0.04,0.01,0.48,0.85)

    !!! tip "למה Bridged?"
        עם NAT, ה-VM מסתתר מאחורי כתובת ה-IP של המחשב. Bridged נותן לו כתובת משלו ברשת, כמו
        למחשב נפרד.

6. ללחוץ על **Configure Adapters** ולסמן רק את המתאם הפיזי שבשימוש. המחשב שלי מחובר ב-Wi-Fi, אז
   אני משאיר רק את **Realtek 8822CE Wireless LAN 802.11ac PCI-E NIC**. השמות במחשבים אחרים יהיו
   שונים. ללחוץ על **OK**.

    ![גישור למתאם ה-Wi-Fi בלבד.](yt:q9uG86FcqVA@5:02#crop=0.045,0.045,0.2,0.29)

7. ללחוץ על **OK** ולהפעיל את ה-VM.

## התקנת תוכנת הרובוט וחיבור התקני USB

להמשיך בפרק 8 כדי להתקין את Arduino, את Docker ואת ROS 2, ולהריץ כל פקודה בתוך ה-VM.

כשמחברים התקן USB, למשל לוח ה-ESP32 של הרובוט, VMware שואלת אם לחבר אותו ל-Windows (המארח) או
ל-VM.

![חיבור גשר ה-USB-to-UART מדגם CP2102 של ה-ESP32 למארח או ל-VM.](yt:q9uG86FcqVA@5:26#crop=0.355,0.365,0.29,0.28)

- **Connect to the host** אם Arduino IDE רץ ב-Windows.
- **Connect to a virtual machine** (`Ubuntu 22.04`) אם Arduino IDE רץ ב-VM.

לא לסמן את **Remember my choice and do not ask again** עד שבטוחים בבחירה.
