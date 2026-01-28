import re
import tldextract

def extract_features(url):
    features = []

    # URL length
    features.append(len(url))

    # Count dots
    features.append(url.count('.'))

    # HTTPS or not
    features.append(1 if url.startswith('https') else 0)

    # '@' symbol
    features.append(1 if '@' in url else 0)

    # IP address in URL
    ip_pattern = re.compile(r'(\d{1,3}\.){3}\d{1,3}')
    features.append(1 if ip_pattern.search(url) else 0)

    # Subdomain count
    ext = tldextract.extract(url)
    features.append(ext.subdomain.count('.') + 1 if ext.subdomain else 0)

    return features
