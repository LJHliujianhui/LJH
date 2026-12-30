# generate_readmes.py
# 运行：python3 generate_readmes.py

SITE = "https://xwz.ljhliu.dpdns.org"
LSKY = "https://lsky.ljhliu.dpdns.org"

LANGS = ["zh-CN", "en", "zh-TW", "ja", "ko", "es", "fr", "de", "ru", "ar", "pt", "it"]

T = {
    "zh-CN": {
        "name": "简体中文", "live": "在线访问博客", "image": "Lsky Pro 图床",
        "about": "项目简介",
        "welcome": "欢迎访问 **LJH的小网站**！本项目托管于 `xwz.ljhliu.dpdns.org`，同时提供自建图床服务。",
        "main": "主站地址", "imagehost": "图床地址（Lsky Pro）", "maintainer": "维护者",
        "features": "网站特色", "f1": "快速访问与轻量级页面体验",
        "f2": "集成 **Lsky Pro** 图床，支持图片上传与外链托管",
        "f3": "适配移动端与桌面端浏览", "f4": "持续维护与更新",
        "quick": "快速链接", "q1": "进入 LJH的小网站", "q2": "进入 Lsky Pro 图床",
        "changelog": "更新记录", "latest": "网站正式上线并开放访问，新增 Lsky Pro 图床服务",
    },
    "en": {
        "name": "English", "live": "Live Blog", "image": "Lsky Pro Image Host",
        "about": "About",
        "welcome": "Welcome to **LJH's Website**! Hosted at `xwz.ljhliu.dpdns.org`, with a self-hosted image host.",
        "main": "Main Site", "imagehost": "Image Host (Lsky Pro)", "maintainer": "Maintainer",
        "features": "Features", "f1": "Fast access and lightweight pages",
        "f2": "Integrated **Lsky Pro** image host for uploads and external links",
        "f3": "Responsive on mobile and desktop", "f4": "Continuously maintained and updated",
        "quick": "Quick Links", "q1": "Visit LJH's Website", "q2": "Visit Lsky Pro Image Host",
        "changelog": "Changelog", "latest": "Website officially launched with Lsky Pro image hosting",
    },
    "zh-TW": {
        "name": "繁體中文", "live": "線上訪問部落格", "image": "Lsky Pro 圖床",
        "about": "專案簡介",
        "welcome": "歡迎訪問 **LJH的小網站**！本專案託管於 `xwz.ljhliu.dpdns.org`，同時提供自架圖床服務。",
        "main": "主站地址", "imagehost": "圖床地址（Lsky Pro）", "maintainer": "維護者",
        "features": "網站特色", "f1": "快速訪問與輕量化頁面體驗",
        "f2": "整合 **Lsky Pro** 圖床，支援圖片上傳與外鏈託管",
        "f3": "適配行動裝置與桌面端瀏覽", "f4": "持續維護與更新",
        "quick": "快速連結", "q1": "進入 LJH的小網站", "q2": "進入 Lsky Pro 圖床",
        "changelog": "更新記錄", "latest": "網站正式上線並開放訪問，新增 Lsky Pro 圖床服務",
    },
    "ja": {
        "name": "日本語", "live": "ブログを開く", "image": "Lsky Pro 画像ホスティング",
        "about": "プロジェクト概要",
        "welcome": "**LJH のウェブサイト**へようこそ！`xwz.ljhliu.dpdns.org` で公開し、セルフホスト画像ホスティングも提供しています。",
        "main": "メインサイト", "imagehost": "画像ホスティング（Lsky Pro）", "maintainer": "管理者",
        "features": "サイトの特徴", "f1": "高速アクセスと軽量なページ",
        "f2": "**Lsky Pro** を統合し画像アップロードと外部リンクに対応",
        "f3": "モバイル・デスクトップに最適化", "f4": "継続的にメンテナンス",
        "quick": "クイックリンク", "q1": "LJH のウェブサイトへ", "q2": "Lsky Pro 画像ホスティングへ",
        "changelog": "更新履歴", "latest": "サイトを正式公開し、Lsky Pro 画像ホスティングを追加",
    },
    "ko": {
        "name": "한국어", "live": "블로그 방문", "image": "Lsky Pro 이미지 호스팅",
        "about": "프로젝트 소개",
        "welcome": "**LJH의 웹사이트**에 오신 것을 환영합니다! `xwz.ljhliu.dpdns.org`에 호스팅되며 자체 이미지 호스팅을 제공합니다.",
        "main": "메인 사이트", "imagehost": "이미지 호스팅(Lsky Pro)", "maintainer": "관리자",
        "features": "사이트 특징", "f1": "빠른 접속과 경량 페이지",
        "f2": "**Lsky Pro** 이미지 호스팅 통합, 업로드 및 외부 링크 지원",
        "f3": "모바일과 데스크톱에 최적화", "f4": "지속적인 유지보수",
        "quick": "빠른 링크", "q1": "LJH 웹사이트 방문", "q2": "Lsky Pro 이미지 호스팅 방문",
        "changelog": "업데이트 기록", "latest": "웹사이트 정식 오픈 및 Lsky Pro 이미지 호스팅 추가",
    },
    "es": {
        "name": "Español", "live": "Visitar blog", "image": "Lsky Pro Host de imágenes",
        "about": "Acerca del proyecto",
        "welcome": "Bienvenido a **LJH's Website**! Alojado en `xwz.ljhliu.dpdns.org`, con alojamiento de imágenes propio.",
        "main": "Sitio principal", "imagehost": "Host de imágenes (Lsky Pro)", "maintainer": "Mantenedor",
        "features": "Características", "f1": "Acceso rápido y páginas ligeras",
        "f2": "**Lsky Pro** integrado para subir imágenes y enlaces externos",
        "f3": "Adaptado a móvil y escritorio", "f4": "Mantenimiento y actualizaciones continuas",
        "quick": "Enlaces rápidos", "q1": "Visitar LJH's Website", "q2": "Visitar Lsky Pro",
        "changelog": "Registro de cambios", "latest": "Sitio lanzado oficialmente con Lsky Pro",
    },
    "fr": {
        "name": "Français", "live": "Visiter le blog", "image": "Lsky Pro hébergement d'images",
        "about": "À propos",
        "welcome": "Bienvenue sur **LJH's Website** ! Hébergé sur `xwz.ljhliu.dpdns.org`, avec un hébergement d'images auto-hébergé.",
        "main": "Site principal", "imagehost": "Hébergement d'images (Lsky Pro)", "maintainer": "Mainteneur",
        "features": "Fonctionnalités", "f1": "Accès rapide et pages légères",
        "f2": "**Lsky Pro** intégré pour l'upload et les liens externes",
        "f3": "Adapté mobile et bureau", "f4": "Maintenance et mises à jour continues",
        "quick": "Liens rapides", "q1": "Visiter LJH's Website", "q2": "Visiter Lsky Pro",
        "changelog": "Journal des modifications", "latest": "Site officiellement lancé avec Lsky Pro",
          },
    "de": {
        "name": "Deutsch", "live": "Blog besuchen", "image": "Lsky Pro Bildhosting",
        "about": "Projektübersicht",
        "welcome": "Willkommen auf **LJH's Website**! Gehostet auf `xwz.ljhliu.dpdns.org`, mit selbst gehostetem Bildhosting.",
        "main": "Hauptseite", "imagehost": "Bildhosting (Lsky Pro)", "maintainer": "Maintainer",
        "features": "Funktionen", "f1": "Schneller Zugriff und leichte Seiten",
        "f2": "**Lsky Pro** integriert für Uploads und externe Links",
        "f3": "Mobil und Desktop optimiert", "f4": "Laufende Wartung und Updates",
        "quick": "Schnelllinks", "q1": "LJH's Website besuchen", "q2": "Lsky Pro besuchen",
        "changelog": "Änderungsprotokoll", "latest": "Website offiziell gestartet mit Lsky Pro",
    },
    "ru": {
        "name": "Русский", "live": "Открыть блог", "image": "Lsky Pro хостинг изображений",
        "about": "О проекте",
        "welcome": "Добро пожаловать на **LJH's Website**! Размещено на `xwz.ljhliu.dpdns.org`, также предоставляется собственный хостинг изображений.",
        "main": "Основной сайт", "imagehost": "Хостинг изображений (Lsky Pro)", "maintainer": "Сопровождающий",
        "features": "Особенности", "f1": "Быстрый доступ и лёгкие страницы",
        "f2": "Интегрирован **Lsky Pro** для загрузки и внешних ссылок",
        "f3": "Адаптация под мобильные и ПК", "f4": "Постоянное обслуживание и обновления",
        "quick": "Быстрые ссылки", "q1": "Перейти на LJH's Website", "q2": "Перейти на Lsky Pro",
        "changelog": "История обновлений", "latest": "Сайт официально запущен, добавлен Lsky Pro",
    },
    "ar": {
        "name": "العربية", "live": "زيارة المدونة", "image": "استضافة الصور Lsky Pro",
        "about": "حول المشروع",
        "welcome": "مرحبًا بك في **LJH's Website**! مستضاف على `xwz.ljhliu.dpdns.org` مع خدمة استضافة صور ذاتية.",
        "main": "الموقع الرئيسي", "imagehost": "استضافة الصور (Lsky Pro)", "maintainer": "المشرف",
        "features": "الميزات", "f1": "وصول سريع وصفحات خفيفة",
        "f2": "تكامل **Lsky Pro** لرفع الصور والروابط الخارجية",
        "f3": "متوافق مع الجوال وسطح المكتب", "f4": "صيانة وتحديث مستمران",
        "quick": "روابط سريعة", "q1": "زيارة LJH's Website", "q2": "زيارة Lsky Pro",
        "changelog": "سجل التحديثات", "latest": "تم إطلاق الموقع رسميًا مع Lsky Pro",
    },
    "pt": {
        "name": "Português", "live": "Visitar blog", "image": "Lsky Pro hospedagem de imagens",
        "about": "Sobre",
        "welcome": "Bem-vindo ao **LJH's Website**! Hospedado em `xwz.ljhliu.dpdns.org`, com hospedagem de imagens própria.",
        "main": "Site principal", "imagehost": "Hospedagem de imagens (Lsky Pro)", "maintainer": "Mantenedor",
        "features": "Recursos", "f1": "Acesso rápido e páginas leves",
        "f2": "**Lsky Pro** integrado para upload e links externos",
        "f3": "Adaptado a celular e desktop", "f4": "Manutenção e atualizações contínuas",
        "quick": "Links rápidos", "q1": "Visitar LJH's Website", "q2": "Visitar Lsky Pro",
        "changelog": "Registro de alterações", "latest": "Site lançado oficialmente com Lsky Pro",
    },
    "it": {
        "name": "Italiano", "live": "Visita il blog", "image": "Lsky Pro hosting immagini",
        "about": "Informazioni",
        "welcome": "Benvenuto su **LJH's Website**! Ospitato su `xwz.ljhliu.dpdns.org`, con hosting immagini self-hosted.",
        "main": "Sito principale", "imagehost": "Hosting immagini (Lsky Pro)", "maintainer": "Manutentore",
        "features": "Caratteristiche", "f1": "Accesso rapido e pagine leggere",
        "f2": "**Lsky Pro** integrato per upload e link esterni",
        "f3": "Ottimizzato per mobile e desktop", "f4": "Manutenzione e aggiornamenti continui",
        "quick": "Link rapidi", "q1": "Visita LJH's Website", "q2": "Visita Lsky Pro",
        "changelog": "Registro modifiche", "latest": "Sito ufficialmente lanciato con Lsky Pro",
    },
}


def filename(code: str) -> str:
    return "README.md" if code == "zh-CN" else f"README.{code}.md"


def nav() -> str:
    items = [
        f'<a href="./{filename(c)}">{T[c]["name"]}</a>'
        for c in LANGS
    ]
    return " · ".join(items)


TEMPLATE = """# LJH

<p align="center">
  {nav}
</p>

🌐 **{live}**: [{site}]({site})  
🖼️ **{image}**: [{lsky}]({lsky})

## 📖 {about}

{welcome}

- **{main}**: {site}
- **{imagehost}**: {lsky}
- **{maintainer}**: ljhliu

## ✨ {features}

- 🚀 {f1}
- 🖼️ {f2}
- 📱 {f3}
- 🔄 {f4}

## 🔗 {quick}

- 👉 **[{q1}]({site})**
- 🖼️ **[{q2}]({lsky})**

## 📝 {changelog}

- **{latest}**

---

© ljhliu | Powered by GitHub Pages & DPDNS
"""


def main():
    for code in LANGS:
        d = T[code]
        content = TEMPLATE.format(
            nav=nav(),
            site=SITE,
            lsky=LSKY,
            **d,
        )
        path = filename(code)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"generated: {path}")


if __name__ == "__main__":
    main()
