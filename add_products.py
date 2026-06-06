import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'operonix_backend.settings')
django.setup()

from api.models import Product

products = [
    {
        'identifier': 'erp-system',
        'image_url': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600',
        'category': 'erp',
        'tags': ['ERP', 'Enterprise', 'Finance', 'Automation'],
        'price_min': 5000,
        'price_max': 15000,
        'title_ru': 'Интегрированная ERP Система',
        'title_uz': 'Integratsiyalashgan ERP Tizimi',
        'title_en': 'Integrated ERP System',
        'description_ru': 'Комплексная автоматизация всех бизнес-процессов: от производства и закупок до бухгалтерии и продаж.',
        'description_uz': 'Barcha biznes jarayonlarini kompleks avtomatlashtirish: ishlab chiqarish va xaridlardan tortib buxgalteriya va sotuvgacha.',
        'description_en': 'Comprehensive automation of all business processes: from production and procurement to accounting and sales.',
        'detailed_description_ru': 'Наша ERP система позволяет полностью автоматизировать деятельность предприятия. Включает модули: управление производством, складской учет, закупки, продажи, бухгалтерию, HR и CRM.',
        'detailed_description_uz': 'Bizning ERP tizimimiz korxona faoliyatini to\'liq avtomatlashtirish imkonini beradi.',
        'detailed_description_en': 'Our ERP system allows complete automation of enterprise operations. Includes modules: production, inventory, procurement, sales, accounting, HR, and CRM.',
        'price_formatted_ru': 'от $5,000',
        'price_formatted_uz': '$5,000 dan',
        'price_formatted_en': 'from $5,000',
        'features_ru': ['Автоматизация производства', 'Управление складом', 'Финансовый учет', 'Отчетность', 'Интеграция с 1С'],
        'features_uz': ['Ishlab chiqarishni avtomatlashtirish', 'Omborni boshqarish', 'Moliyaviy hisob', 'Hisobot', '1C bilan integratsiya'],
        'features_en': ['Production automation', 'Warehouse management', 'Financial accounting', 'Reporting', '1C integration'],
    },
    {
        'identifier': 'crm-system',
        'image_url': 'https://images.unsplash.com/photo-1552581234-26160f608093?w=600',
        'category': 'crm',
        'tags': ['CRM', 'Sales', 'Analytics', 'Customers'],
        'price_min': 2000,
        'price_max': 8000,
        'title_ru': 'Интеллектуальная CRM Система',
        'title_uz': 'Intellektual CRM Tizimi',
        'title_en': 'Intelligent CRM System',
        'description_ru': 'Управление воронкой продаж, автоматизация взаимодействия с клиентами, аналитика лидов и сделок.',
        'description_uz': "Savdo hunisini boshqarish, mijozlar bilan o'zaro aloqani avtomatlashtirish, lidlar va bitimlar tahlili.",
        'description_en': 'Sales funnel management, customer interaction automation, leads and deals analytics.',
        'detailed_description_ru': 'CRM система с AI аналитикой. Автоматизация маркетинга, управление лидами, прогнозирование продаж.',
        'detailed_description_uz': 'AI tahlili bilan CRM tizimi. Marketingni avtomatlashtirish, lidalarni boshqarish, savdo prognozi.',
        'detailed_description_en': 'CRM system with AI analytics. Marketing automation, lead management, sales forecasting.',
        'price_formatted_ru': 'от $2,000',
        'price_formatted_uz': '$2,000 dan',
        'price_formatted_en': 'from $2,000',
        'features_ru': ['Управление лидами', 'Автоматизация маркетинга', 'Отчеты и дашборды', 'Интеграция с соцсетями'],
        'features_uz': ['Lidlarni boshqarish', 'Marketingni avtomatlashtirish', 'Hisobotlar va dashbordlar', 'Ijtimoiy tarmoqlar bilan integratsiya'],
        'features_en': ['Lead management', 'Marketing automation', 'Reports and dashboards', 'Social media integration'],
    },
    {
        'identifier': 'hr-system',
        'image_url': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?w=600',
        'category': 'hr',
        'tags': ['HR', 'Payroll', 'Recruitment', 'Employees'],
        'price_min': 2500,
        'price_max': 10000,
        'title_ru': 'HR & Payroll Система',
        'title_uz': 'HR va Ish Haqi Tizimi',
        'title_en': 'HR & Payroll System',
        'description_ru': 'Автоматизация кадрового учета, расчет зарплаты, управление персоналом и рекрутинг.',
        'description_uz': "Kadrlar hisobini avtomatlashtirish, ish haqini hisoblash, xodimlarni boshqarish va rekruting.",
        'description_en': 'HR automation, payroll calculation, personnel management and recruitment.',
        'detailed_description_ru': 'Полный цикл управления персоналом: подбор, адаптация, оценка, обучение, расчет ЗП.',
        'detailed_description_uz': "Xodimlarni boshqarishning to'liq tsikli: tanlash, moslashtirish, baholash, o'qitish, ish haqini hisoblash.",
        'detailed_description_en': 'Complete HR cycle: recruitment, onboarding, evaluation, training, payroll.',
        'price_formatted_ru': 'от $2,500',
        'price_formatted_uz': '$2,500 dan',
        'price_formatted_en': 'from $2,500',
        'features_ru': ['Рекрутинг', 'Расчет зарплаты', 'Оценка персонала', 'Кадровый документооборот'],
        'features_uz': ['Rekruting', "Ish haqini hisoblash", 'Xodimlarni baholash', "Kadrlar hujjat aylanishi"],
        'features_en': ['Recruitment', 'Payroll calculation', 'Employee evaluation', 'HR document management'],
    },
]

for product_data in products:
    obj, created = Product.objects.get_or_create(
        identifier=product_data['identifier'],
        defaults=product_data
    )
    if created:
        print(f"✅ Added: {obj.title_ru}")
    else:
        print(f"⏭️ Already exists: {obj.title_ru}")

print(f"\n📊 Total products in DB: {Product.objects.count()}")