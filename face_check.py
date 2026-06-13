# =====================================================================
# 👤 APP DEVELOPER: OmarAlAzawy
# 📜 RIGHTS: Copyright © 2026 OmarAlAzawy. All Rights Reserved.
# 🚀 PROJECT: AI Face Scanner for Iraq Team (High-Speed Multithreading)
# =====================================================================

import requests
import cv2
import webbrowser
from concurrent.futures import ThreadPoolExecutor
import tkinter as tk
from tkinter import messagebox

# حقوق الملكية الفكرية الثابتة في متغيرات النظام (حقوق رقمية محمية)
__author__ = "OmarAlAzawy"
__copyright__ = "Copyright 2026, OmarAlAzawy"
__license__ = "Proprietary"
__version__ = "1.0.0"

# اسم الصورة الجماعية في مجلدك
local_image_path = "test.jpg.webp"

def process_and_upload_face(face_data):
    """دالة المعالجة والرفع الخارقة تحت توقيع المطور OmarAlAzawy"""
    idx, (x, y, w, h), image = face_data
    try:
        offset_w = int(w * 0.35)
        offset_h = int(h * 0.35)
        
        y1 = max(0, y - offset_h)
        y2 = min(image.shape[0], y + h + offset_h)
        x1 = max(0, x - offset_w)
        x2 = min(image.shape[1], x + w + offset_w)
        
        face_crop = image[y1:y2, x1:x2]
        face_crop = cv2.resize(face_crop, (400, 400), interpolation=cv2.INTER_LANCZOS4)
        success, encoded_image = cv2.imencode('.jpg', face_crop, [int(cv2.IMWRITE_JPEG_QUALITY), 95])
        if not success: 
            return None
            
        img_bytes = encoded_image.tobytes()
        
        upload_response = requests.post(
            "https://catbox.moe/user/api.php",
            data={"reqtype": "fileupload", "userhash": ""},
            files={"fileToUpload": f"omaralazawy_player_{idx}.jpg", "file": img_bytes}
        )
        
        if upload_response.status_code == 200 and "files.catbox.moe" in upload_response.text:
            return upload_response.text.strip()
    except:
        return None

def start_scan():
    """بدء الفحص الصاروخي مع عرض بصمة الحقوق"""
    status_label.config(text="🔄 جاري تحليل الوجوه محلياً بواسطة نظام OmarAlAzawy...", fg="#FFD700")
    root.update()
    
    image = cv2.imread(local_image_path)
    if image is None:
        status_label.config(text="❌ خطأ: لم يتم العثور على صورة test.jpg.webp", fg="#FF6347")
        messagebox.showerror("خطأ في الملف", "تأكد من وجود صورة test.jpg.webp بجانب كود OmarAlAzawy!")
        return
        
    xml_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(xml_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=6, minSize=(25, 25))
    
    if len(faces) == 0:
        status_label.config(text="❌ لم يتم اكتشاف أي وجوه في الصورة الجماعية.", fg="#FF6347")
        return
        
    faces_to_process = faces[:5] # فحص أول 5 وجوه بالتوازي لحماية الذاكرة
    status_label.config(text=f"💡 تم اكتشاف {len(faces)} وجه. جاري الرفع الصاروخي لـ {len(faces_to_process)} وجوه...", fg="#00FF7F")
    root.update()
    
    face_tasks = [(i, face, image) for i, face in enumerate(faces_to_process)]
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(process_and_upload_face, face_tasks)
        
    for url in results:
        if url:
            google_lens_url = f"https://lens.google.com/uploadbyurl?url={url}"
            webbrowser.open(google_lens_url)
            
    status_label.config(text=f"✨ اكتملت العملية بنجاح! جميع الحقوق محفوظة لـ {__author__}.", fg="#00FFFF")

def show_about():
    """نافذة منبثقة رسمية تؤكد ملكيتك للتطبيق"""
    messagebox.showinfo(
        "حول التطبيق / About", 
        f"تطبيق كاشف الوجوه الذكي لمنتخب العراق\n\n"
        f"المطور الرئيسي: {__author__}\n"
        f"الإصدار: {__version__}\n"
        f"الحقوق: {__copyright__}\n\n"
        f"تم التطوير والتشفير بنجاح ⚡"
    )

# --- بناء واجهة التطبيق التفاعلية الموقعة ---
root = tk.Tk()
root.title(f"OmarAlAzawy Face Scanner v{__version__} 🚀")
root.geometry("500x350")
root.configure(bg="#121218") # خلفية داكنة بريميوم لحماية العين

# 1. عنوان التطبيق العلوي مع اسمك
title_label = tk.Label(
    root, 
    text="ماسح وجوه أسود الرافدين الذكي ⚽", 
    font=("Arial", 16, "bold"), 
    bg="#121218", 
    fg="#ffffff",
    pady=10
)
title_label.pack()

# 2. نص المطور الثابت لحفظ الحقوق على الواجهة
dev_label = tk.Label(
    root, 
    text=f"By: {__author__}", 
    font=("Arial", 10, "italic"), 
    bg="#121218", 
    fg="#00FF7F" # لون أخضر نيون مميز لاسمك
)
dev_label.pack()

# 3. نص الحالة الديناميكي
status_label = tk.Label(
    root, 
    text="النظام جاهز. اضغط على الزر أدناه لبدء الفحص بالتوازي الصاروخي...", 
    font=("Arial", 11), 
    bg="#121218", 
    fg="#b0b0b5",
    wraplength=420,
    pady=15
)
status_label.pack()

# 4. زر الفحص الرئيسي
scan_button = tk.Button(
    root, 
    text="ابدأ الفحص والبحث الجماعي ⚡", 
    font=("Arial", 12, "bold"), 
    bg="#00aa50", 
    fg="#ffffff", 
    activebackground="#008840",
    activeforeground="#ffffff",
    padx=20, 
    pady=8,
    cursor="hand2",
    command=start_scan
)
scan_button.pack(pady=10)

# 5. زر التأكيد على الحقوق (About Me)
about_button = tk.Button(
    root, 
    text="📜 عرض وثيقة الحقوق والملكية", 
    font=("Arial", 9, "bold"), 
    bg="#2a2a3a", 
    fg="#b0b0b5", 
    activebackground="#1e1e2f",
    activeforeground="#ffffff",
    command=show_about,
    bd=0,
    cursor="hand2"
)
about_button.pack(pady=10)

# تشغيل التطبيق
root.mainloop()
