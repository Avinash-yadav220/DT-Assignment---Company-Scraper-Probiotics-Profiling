import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json
from datetime import datetime
import time
import re

class CompanyScraper:
    def __init__(self, url):
        self.url = url
        self.base_url = url.rstrip('/')
        self.domain = urlparse(url).netloc
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        self.pages_visited = []
        self.pages_content = {}
        self.errors = []
        
    def scrape(self):
        """Main scraping function"""
        print(f"[SCRAPING] {self.url}...")

        
        # Priority pages to visit
        priority_paths = [
            '',
            '/',
            '/about',
            '/about-us',
            '/company',
            '/products',
            '/services',
            '/solutions',
            '/contact',
            '/careers'
        ]
        
        # Fetch each page
        for path in priority_paths[:10]:  # Max 10 pages
            try:
                page_url = urljoin(self.base_url, path)
                
                # Don't revisit same URL
                if page_url in self.pages_visited:
                    continue
                
                # Only scrape same domain
                if urlparse(page_url).netloc != self.domain:
                    continue
                
                print(f"  > Visiting {page_url}...")

                response = self.session.get(page_url, timeout=10)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    
                    # Remove script and style tags
                    for script in soup(['script', 'style']):
                        script.decompose()
                    
                    text = soup.get_text(separator=' ', strip=True)[:5000]
                    self.pages_content[path or '/'] = text
                    self.pages_visited.append(page_url)
                else:
                    self.errors.append(f"Page {page_url} returned {response.status_code}")
                
                time.sleep(1)  # Be polite - wait 1 second between requests
                
            except requests.exceptions.Timeout:
                self.errors.append(f"Timeout: {page_url}")
            except requests.exceptions.ConnectionError:
                self.errors.append(f"Connection failed: {page_url}")
            except Exception as e:
                self.errors.append(f"Error on {page_url}: {str(e)}")
        
        # Extract company info
        return self.extract_info()
    
    def extract_info(self):
        """Extract structured company information"""
        all_text = ' '.join(self.pages_content.values()).lower()
        
        # A) IDENTITY
        company_name = self.extract_company_name()
        
        # B) BUSINESS SUMMARY
        business_summary = self.extract_business_summary(all_text)
        offerings = self.extract_offerings(all_text)
        segments = self.extract_segments(all_text)
        
        # C) EVIDENCE
        key_pages = list(self.pages_content.keys())
        signals = self.find_signals(all_text)
        socials = self.find_social_links()
        
        # D) CONTACT
        emails = self.find_emails(all_text)
        phones = self.find_phones(all_text)
        address = "Not found"
        
        # E) HIRING
        careers_url = "Not found"
        if '/careers' in key_pages or '/jobs' in key_pages:
            careers_url = urljoin(self.base_url, '/careers')
        
        # F) METADATA
        result = {
            "A_IDENTITY": {
                "company_name": company_name,
                "website_url": self.url,
                "tagline": "Not found"
            },
            "B_BUSINESS_SUMMARY": {
                "what_they_do": business_summary,
                "primary_offerings": offerings,
                "target_segments": segments
            },
            "C_EVIDENCE": {
                "key_pages_detected": key_pages,
                "signals_found": signals,
                "social_links": socials
            },
            "D_CONTACT": {
                "emails": emails,
                "phones": phones,
                "address": address,
                "contact_page": urljoin(self.base_url, '/contact')
            },
            "E_TEAM_HIRING": {
                "careers_page": careers_url
            },
            "F_METADATA": {
                "scrape_timestamp": datetime.now().isoformat(),
                "pages_visited": self.pages_visited,
                "pages_crawled": len(self.pages_visited),
                "errors_and_limitations": self.errors if self.errors else "None"
            }
        }
        
        return result
    
    def extract_company_name(self):
        """Extract company name from title tag"""
        try:
            response = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            title = soup.find('title')
            if title:
                name = title.string.strip().split('|')[0].strip()
                return name
        except:
            pass
        return "Not found"
    
    def extract_business_summary(self, all_text):
        """Infer what company does from text"""
        keywords = {
            'probiotics': 'Probiotic manufacturing/research company',
            'manufacturer': 'Manufacturing company',
            'software': 'Software/IT services company',
            'consulting': 'Business consulting company',
            'pharma': 'Pharmaceutical company',
            'biotech': 'Biotechnology company'
        }
        
        for keyword, summary in keywords.items():
            if keyword in all_text:
                return summary
        
        return "Not found - unable to determine from website"
    
    def extract_offerings(self, all_text):
        """Extract products/services offered"""
        offerings = []
        
        keywords = ['product', 'service', 'solution', 'offering', 'strain', 'probiotic']
        if any(kw in all_text for kw in keywords):
            offerings.append('See products page for details')
        
        return offerings if offerings else ["Not found"]
    
    def extract_segments(self, all_text):
        """Extract target customer segments"""
        segments = []
        
        segment_keywords = {
            'healthcare': 'Healthcare',
            'pharmaceutical': 'Pharmaceutical',
            'food': 'Food & Beverage',
            'agriculture': 'Agriculture',
            'consumer': 'Consumer/Retail',
            'animal': 'Animal Health'
        }
        
        for keyword, segment in segment_keywords.items():
            if keyword in all_text:
                segments.append(segment)
        
        return segments if segments else ["Not found"]
    
    def find_signals(self, all_text):
        """Find business proof signals"""
        signals = []
        
        signal_keywords = {
            'case study': 'Case studies present',
            'testimonial': 'Customer testimonials',
            'award': 'Awards/recognitions',
            'certification': 'Certifications',
            'gmp': 'GMP certified',
            'iso': 'ISO certified',
            'patent': 'Patents',
            'research': 'Research/R&D mentioned'
        }
        
        for keyword, signal in signal_keywords.items():
            if keyword in all_text:
                signals.append(signal)
        
        return signals if signals else ["No signals detected"]
    
    def find_social_links(self):
        """Find social media links"""
        socials = []
        socials_found = False
        
        try:
            response = self.session.get(self.base_url, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            social_platforms = {
                'linkedin': 'LinkedIn',
                'twitter': 'Twitter/X',
                'facebook': 'Facebook',
                'instagram': 'Instagram',
                'youtube': 'YouTube'
            }
            
            links = soup.find_all('a', href=True)
            for link in links:
                href = link['href'].lower()
                for platform, name in social_platforms.items():
                    if platform in href:
                        socials.append(f"{name}: Found")
                        socials_found = True
        except:
            pass
        
        return socials if socials_found else ["Not found"]
    
    def find_emails(self, all_text):
        """Extract email addresses using regex"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = list(set(re.findall(email_pattern, all_text)))
        return emails[:5] if emails else ["Not found"]  # Return max 5
    
    def find_phones(self, all_text):
        """Extract phone numbers using regex"""
        # Simple pattern for international formats
        phone_pattern = r'[\+]?[(]?[0-9]{1,4}[)]?[-\s\.]?[(]?[0-9]{1,4}[)]?[-\s\.]?[0-9]{1,9}'
        phones = list(set(re.findall(phone_pattern, all_text)))
        return phones[:3] if phones else ["Not found"]  # Return max 3


def main():
    """Run scraper from command line"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python scraper.py <URL>")
        print("Example: python scraper.py https://www.sanzymebiologics.com")
        sys.exit(1)
    
    url = sys.argv[1]
    
    # Validate URL
    if not url.startswith('http'):
        url = 'https://' + url
    
    scraper = CompanyScraper(url)
    result = scraper.scrape()
    
    # Pretty print JSON
    print("\n" + "="*80)
    print(json.dumps(result, indent=2))
    print("="*80)
    
    return result


if __name__ == '__main__':
    main()
