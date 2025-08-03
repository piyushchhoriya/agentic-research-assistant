"""PaperStatExtractor: grabs n, p-value, CI from a PubMed / HTML article."""

import re, requests, bs4, logging
logging.basicConfig(level=logging.INFO)

class PaperStatExtractor:
    _number = r"\d+(?:\.\d+)?"

    def __call__(self, url: str) -> dict:
        logging.info("Fetching %s", url)
        html = requests.get(url, timeout=10).text
        text = bs4.BeautifulSoup(html, "html.parser").get_text(" ", strip=True)

        match = lambda pat: re.search(pat, text, re.I)
        return {
            "sample_size": match(rf"\bn\s*=\s*({_number})") and match(rf"\bn\s*=\s*({_number})").group(1),
            "p_value":     match(rf"\bp\s*[<=>]\s*({_number})") and match(rf"\bp\s*[<=>]\s*({_number})").group(1),
            "confidence_interval": (
                match(rf"95% CI\s*[\(\[]\s*({_number}).+?({_number})")
                and match(rf"95% CI\s*[\(\[]\s*({_number}).+?({_number})").groups()
            ),
        }
