"""04C 初雪 assets shared by both language editions."""

mark = '<img width="42" height="42" src="images/brand/04c.png" alt="">'
icon_links = """  <link rel="icon" href="favicon.ico?v=04c" sizes="16x16 32x32 48x48 64x64">
  <link rel="icon" href="favicon.svg?v=04c" type="image/svg+xml" sizes="any">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=04c">"""


def share(site, name, alt):
    return f"""  <meta property="og:image" content="{site}images/brand/04c-{name}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{alt}">
  <meta name="twitter:card" content="summary_large_image">"""
