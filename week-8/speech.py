import re, speech_recognition as sr

r = sr.Recognizer()
with sr.Microphone() as mic:
    r.adjust_for_ambient_noise(mic, duration=0.6)
    print("พูดว่า 'สวัสดี เช่น หมุนมอเตอร์ไปที่ 90 องศา' หรือพูด 'หยุดการทำงาน' เพื่อหยุด")

    while True:
        try:
            audio = r.listen(mic, timeout=6, phrase_time_limit=10)
            text = r.recognize_google(audio, language="th-TH")
            print("ได้ยิน : ", text)

            # >>> บันทึกลงไฟล์ reccord.text <<<
            with open("reccord.text", "a", encoding="utf-8") as f:
                f.write(text + "\n")

            if text.startswith("สวัสดี"):
                cmd = text.replace("สวัสดี", "", 1).strip()
                m = re.search(r"(\d+)", cmd)
                angle = int(m.group(1)) if m else None
                print("สวัสดี :", cmd, " | มุม :", angle)

            elif "หยุดการทำงาน" in text:
                print("หยุดการทำงานแล้วครับ")
                break

        except sr.WaitTimeoutError:
            print("ไม่มีเสียงพูดมาได้เลยครับ...")

        except sr.UnknownValueError:
            print("พูดมาได้เลย...")
