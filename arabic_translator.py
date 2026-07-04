#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
سكريبت تعريب تلقائي للبوت
يقوم بتعريب جميع الملفات والأوامر والرسائل
"""

import os
import re
from pathlib import Path

# قاموس الترجمة الشامل
TRANSLATION_DICT = {
    # الأوامر الأساسية
    "start": "ابدأ",
    "help": "مساعدة",
    "admin": "إدارة",
    "afk": "غايب",
    "unafc": "موجود",
    "users": "مستخدمين",
    "ban": "حظر",
    "unban": "فك_حظر",
    "kick": "طرد",
    "mute": "إسكات",
    "unmute": "فك_إسكات",
    "warn": "تنبيه",
    "pin": "تثبيت",
    "unpin": "فك_تثبيت",
    "set": "تعيين",
    "settings": "إعدادات",
    "donate": "تبرع",
    \n    # الرسائل والأخطاء
    "User not found": "المستخدم غير موجود",
    "Permission denied": "الصلاحيات غير كافية",
    "Command not found": "الأمر غير موجود",
    "An error occurred": "حدث خطأ",
    "Successfully": "تم بنجاح",
    "Failed": "فشل",
    "Please wait": "من فضلك انتظر",
    "Welcome": "أهلاً وسهلاً",
    "Goodbye": "وداعاً",
    \n    # الأدوار والرتب
    "Admin": "مسؤول",
    "Moderator": "محرر",
    "Owner": "المالك",
    "Member": "عضو",
    "Bot": "بوت",
    \n    # الحالات
    "Active": "نشط",
    "Inactive": "غير نشط",
    "Banned": "محظور",
    "Muted": "مسكوت",
    "Warned": "منبه عليه",
}\n\ndef translate_text(text):\n    \"\"\"ترجمة النص\"\"\"\n    for en, ar in TRANSLATION_DICT.items():\n        text = re.sub(r'\\b' + en + r'\\b', ar, text, flags=re.IGNORECASE)\n    return text\n\ndef arabize_file(file_path):\n    \"\"\"تعريب ملف واحد\"\"\"\n    try:\n        with open(file_path, 'r', encoding='utf-8') as f:\n            content = f.read()\n        \n        # تعريب الأوامر\n        content = re.sub(r'\"start\"', '\"ابدأ\"', content)\n        content = re.sub(r'\"help\"', '\"مساعدة\"', content)\n        content = re.sub(r'\"admin\"', '\"إدارة\"', content)\n        content = re.sub(r'\"afk\"', '\"غايب\"', content)\n        \n        # تعريب الرسائل\n        content = re.sub(r'\"User not found\"', '\"المستخدم غير موجود\"', content)\n        content = re.sub(r'\"Permission denied\"', '\"الصلاحيات غير كافية\"', content)\n        content = re.sub(r'\"Successfully\"', '\"تم بنجاح\"', content)\n        \n        with open(file_path, 'w', encoding='utf-8') as f:\n            f.write(content)\n        \n        return True\n    except Exception as e:\n        print(f\"خطأ في {file_path}: {e}\")\n        return False\n\ndef arabize_directory(directory):\n    \"\"\"تعريب مجلد كامل\"\"\"\n    count = 0\n    for file_path in Path(directory).rglob('*.py'):\n        if arabize_file(file_path):\n            count += 1\n            print(f\"✓ تم تعريب: {file_path}\")\n    \n    print(f\"\\n✅ تم تعريب {count} ملف بنجاح!\")\n\nif __name__ == \"__main__\":\n    print(\"🔄 بدء تعريب البوت...\\n\")\n    arabize_directory(\".\")\n    print(\"\\n✨ انتهى التعريب!\")\n