from pythonic import create_app, db
from pythonic import models  # تأكد أنه يتم استيراد الموديلات

app = create_app()

with app.app_context():
    db.create_all()
    print("✅ تم إنشاء الجداول بنجاح.")

