from flask import Flask, render_template, Response, send_from_directory
from flask_compress import Compress

app = Flask(__name__)
Compress(app)

SITE_URL = "https://kotana.com.ru"


@app.route("/")
def index_ru():
    return render_template("index.html", lang="ru")


@app.route("/en/")
def index_en():
    return render_template("index.html", lang="en")


@app.route("/partners")
def partners():
    return render_template("partners.html")


def render_case(page, lang):
    ru_url = "/cases" if page == "index" else f"/cases/{page}"
    prefix = "cases/en/" if lang == "en" else "cases/"
    return render_template(f"{prefix}{page}.html", lang=lang, ru_url=ru_url, en_url="/en" + ru_url)


@app.route("/cases", defaults={"lang": "ru"})
@app.route("/en/cases", defaults={"lang": "en"})
def cases(lang):
    return render_case("index", lang)


@app.route("/cases/sale", defaults={"lang": "ru"})
@app.route("/en/cases/sale", defaults={"lang": "en"})
def cases_sale(lang):
    return render_case("sale", lang)


@app.route("/cases/acquisition", defaults={"lang": "ru"})
@app.route("/en/cases/acquisition", defaults={"lang": "en"})
def cases_acquisition(lang):
    return render_case("acquisition", lang)


@app.route("/cases/structure", defaults={"lang": "ru"})
@app.route("/en/cases/structure", defaults={"lang": "en"})
def cases_structure(lang):
    return render_case("structure", lang)


@app.route("/cases/financing", defaults={"lang": "ru"})
@app.route("/en/cases/financing", defaults={"lang": "en"})
def cases_financing(lang):
    return render_case("financing", lang)


@app.route("/cases/special", defaults={"lang": "ru"})
@app.route("/en/cases/special", defaults={"lang": "en"})
def cases_special(lang):
    return render_case("special", lang)


@app.route("/cases/real-estate", defaults={"lang": "ru"})
@app.route("/en/cases/real-estate", defaults={"lang": "en"})
def cases_real_estate(lang):
    return render_case("real-estate", lang)


@app.route("/blog/ma-market-2025")
def blog_ma_market_2025():
    return render_template("blog/ma-market-2025.html")


@app.route("/blog/ma-market-2026-forecast")
def blog_ma_market_2026_forecast():
    return render_template("blog/ma-market-2026-forecast.html")


@app.route("/blog/corporate-lending-2025")
def blog_corporate_lending_2025():
    return render_template("blog/corporate-lending-2025.html")


@app.route("/blog/corporate-lending-2026-forecast")
def blog_corporate_lending_2026_forecast():
    return render_template("blog/corporate-lending-2026-forecast.html")


@app.route("/blog/china-fdi-russia-2025")
def blog_china_fdi_russia_2025():
    return render_template("blog/china-fdi-russia-2025.html")


@app.route("/blog/foreign-companies-return-forecast-2026")
def blog_foreign_companies_return_forecast_2026():
    return render_template("blog/foreign-companies-return-forecast-2026.html")


@app.route("/blog/ppp-market-russia-2025")
def blog_ppp_market_russia_2025():
    return render_template("blog/ppp-market-russia-2025.html")


@app.route("/blog/ipo-market-russia-2025")
def blog_ipo_market_russia_2025():
    return render_template("blog/ipo-market-russia-2025.html")


@app.route("/blog/bond-market-russia-2025")
def blog_bond_market_russia_2025():
    return render_template("blog/bond-market-russia-2025.html")


@app.route("/blog/bond-market-forecast-2026")
def blog_bond_market_forecast_2026():
    return render_template("blog/bond-market-forecast-2026.html")


@app.route("/blog/hotel-real-estate-forecast-2026")
def blog_hotel_real_estate_forecast_2026():
    return render_template("blog/hotel-real-estate-forecast-2026.html")


@app.route("/blog/hotel-real-estate-2025")
def blog_hotel_real_estate_2025():
    return render_template("blog/hotel-real-estate-2025.html")


@app.route("/blog/commercial-real-estate-forecast-2026")
def blog_commercial_real_estate_forecast_2026():
    return render_template("blog/commercial-real-estate-forecast-2026.html")


@app.route("/blog/commercial-real-estate-2025")
def blog_commercial_real_estate_2025():
    return render_template("blog/commercial-real-estate-2025.html")


@app.route("/blog/securitization-ppp-2025")
def blog_securitization_ppp_2025():
    return render_template("blog/securitization-ppp-2025.html")


@app.route("/blog/ppp-market-russia-2025-full")
def blog_ppp_market_russia_2025_full():
    return render_template("blog/ppp-market-russia-2025-full.html")


@app.route("/blog/ppp-market-russia-2026-forecast")
def blog_ppp_market_russia_2026_forecast():
    return render_template("blog/ppp-market-russia-2026-forecast.html")


@app.route("/blog/stock-market-2025")
def blog_stock_market_2025():
    return render_template("blog/stock-market-2025.html")


@app.route("/blog/stock-market-forecast-2026")
def blog_stock_market_forecast_2026():
    return render_template("blog/stock-market-forecast-2026.html")


@app.route("/blog/cfa-market-russia")
def blog_cfa_market_russia():
    return render_template("blog/cfa-market-russia.html")


@app.route("/blog/cybersecurity-market-2025-2026")
def blog_cybersecurity_market_2025_2026():
    return render_template("blog/cybersecurity-market-2025-2026.html")


@app.route("/blog/oil-market-2025-2026")
def blog_oil_market_2025_2026():
    return render_template("blog/oil-market-2025-2026.html")


@app.route("/blog/tobacco-market-2025-2026")
def blog_tobacco_market_2025_2026():
    return render_template("blog/tobacco-market-2025-2026.html")


@app.route("/blog/dog-food-market-2025-2026")
def blog_dog_food_market_2025_2026():
    return render_template("blog/dog-food-market-2025-2026.html")


@app.route("/blog/food-retail-market-2025-2026")
def blog_food_retail_market_2025_2026():
    return render_template("blog/food-retail-market-2025-2026.html")


@app.route("/blog/fashion-retail-2026")
def blog_fashion_retail_2026():
    return render_template("blog/fashion-retail-2026.html")


@app.route("/blog/cosmetics-market-2026")
def blog_cosmetics_market_2026():
    return render_template("blog/cosmetics-market-2026.html")


@app.route("/blog/coal-market-2026")
def blog_coal_market_2026():
    return render_template("blog/coal-market-2026.html")


@app.route("/blog/gold-market-2026")
def blog_gold_market_2026():
    return render_template("blog/gold-market-2026.html")


@app.route("/blog/russia-africa-investment-2026")
def blog_russia_africa_investment_2026():
    return render_template("blog/russia-africa-investment-2026.html")


@app.route("/ru/blog/russia-africa-investment-2026")
def blog_russia_africa_investment_2026_ru():
    return render_template("blog/russia-africa-investment-2026-ru.html")


@app.route("/blog/russia-asia-investment-2026")
def blog_russia_asia_investment_2026():
    return render_template("blog/russia-asia-investment-2026.html")


@app.route("/blog/russia-me-investment-2026")
def blog_russia_me_investment_2026():
    return render_template("blog/russia-me-investment-2026.html")


@app.route("/blog/russia-outbound-investment-2025-2026")
def blog_russia_outbound_investment_2025_2026():
    return render_template("blog/russia-outbound-investment-2025-2026.html")


@app.route("/investment-map")
def investment_map():
    return render_template("blog/investment-map.html", lang="en")


@app.route("/ru/investment-map")
def investment_map_ru():
    return render_template("blog/investment-map.html", lang="ru")


@app.route("/blog/datacenter-market-2026")
def blog_datacenter_market_2026():
    return render_template("blog/datacenter-market-2026.html")


@app.route("/blog/russia-export-revenue-2026")
def blog_russia_export_revenue_2026():
    return render_template("blog/russia-export-revenue-2026.html")


@app.route("/sitemap.xml")
def sitemap():
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
    <url>
        <loc>{SITE_URL}/</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/"/>
        <changefreq>monthly</changefreq>
        <priority>1.0</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/"/>
        <changefreq>monthly</changefreq>
        <priority>0.9</priority>
    </url>
    <url>
        <loc>{SITE_URL}/cases</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases"/>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/cases</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases"/>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>
    <url>
        <loc>{SITE_URL}/cases/sale</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/sale"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/sale"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/cases/sale</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/sale"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/sale"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/cases/acquisition</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/acquisition"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/acquisition"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/cases/acquisition</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/acquisition"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/acquisition"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/cases/structure</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/structure"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/structure"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/cases/structure</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/structure"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/structure"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/cases/financing</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/financing"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/financing"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/cases/financing</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/financing"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/financing"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/cases/special</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/special"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/special"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/cases/special</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/special"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/special"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/cases/real-estate</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/real-estate"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/real-estate"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/en/cases/real-estate</loc>
        <xhtml:link rel="alternate" hreflang="ru" href="{SITE_URL}/cases/real-estate"/>
        <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/cases/real-estate"/>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/ma-market-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/ma-market-2026-forecast</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/corporate-lending-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/corporate-lending-2026-forecast</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/china-fdi-russia-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/foreign-companies-return-forecast-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/ppp-market-russia-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/ipo-market-russia-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/bond-market-russia-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/bond-market-forecast-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/hotel-real-estate-forecast-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/hotel-real-estate-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/commercial-real-estate-forecast-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/commercial-real-estate-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/securitization-ppp-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/ppp-market-russia-2025-full</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/ppp-market-russia-2026-forecast</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/stock-market-2025</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/stock-market-forecast-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/cfa-market-russia</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/cybersecurity-market-2025-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/oil-market-2025-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/tobacco-market-2025-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/dog-food-market-2025-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/food-retail-market-2025-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/fashion-retail-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/cosmetics-market-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/coal-market-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/gold-market-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/russia-africa-investment-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/ru/blog/russia-africa-investment-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/russia-asia-investment-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/russia-me-investment-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/russia-outbound-investment-2025-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/investment-map</loc>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>
    <url>
        <loc>{SITE_URL}/ru/investment-map</loc>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/datacenter-market-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
    <url>
        <loc>{SITE_URL}/blog/russia-export-revenue-2026</loc>
        <changefreq>yearly</changefreq>
        <priority>0.7</priority>
    </url>
</urlset>"""
    return Response(xml, mimetype="application/xml")


@app.route("/favicon.svg")
def favicon_svg():
    return send_from_directory(app.static_folder, "favicon.svg", mimetype="image/svg+xml")


@app.route("/favicon.ico")
def favicon_ico():
    return send_from_directory(app.static_folder, "favicon.ico", mimetype="image/x-icon")


@app.route("/favicon.png")
def favicon_png():
    return send_from_directory(app.static_folder, "favicon.png", mimetype="image/png")


@app.route("/robots.txt")
def robots():
    txt = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}/sitemap.xml"""
    return Response(txt, mimetype="text/plain")


if __name__ == "__main__":
    app.run(debug=True)
