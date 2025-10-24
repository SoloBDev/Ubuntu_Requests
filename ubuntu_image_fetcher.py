#!/usr/bin/env python3
"""
Ubuntu Image Fetcher - Learning Edition
A tool for mindfully collecting images from the web
"""

import requests
import os
import hashlib
from urllib.parse import urlparse
import mimetypes

class UbuntuImageFetcher:
    def __init__(self):
        print("📁 Initializing Ubuntu Image Fetcher...")
        self.download_dir = "Fetched_Images"
        self.downloaded_hashes = set()
        self.load_existing_hashes()
        
    def load_existing_hashes(self):
        """Load hashes of already downloaded images to prevent duplicates"""
        if os.path.exists(self.download_dir):
            print("🔍 Loading existing image hashes...")
            for file in os.listdir(self.download_dir):
                filepath = os.path.join(self.download_dir, file)
                if os.path.isfile(filepath):
                    try:
                        with open(filepath, 'rb') as f:
                            file_hash = hashlib.md5(f.read()).hexdigest()
                            self.downloaded_hashes.add(file_hash)
                    except Exception:
                        continue
    
    def is_safe_to_download(self, response):
        """Safety checks before downloading"""
        content_type = response.headers.get('content-type', '').lower()
        safe_image_types = [
            'image/jpeg', 'image/jpg', 'image/png', 
            'image/gif', 'image/bmp', 'image/webp'
        ]
        
        if not any(safe_type in content_type for safe_type in safe_image_types):
            print(f"⚠️  Unsupported content type: {content_type}")
            return False
        
        # Check file size (limit to 10MB)
        content_length = response.headers.get('content-length')
        if content_length and int(content_length) > 10 * 1024 * 1024:
            print("⚠️  File too large (max 10MB)")
            return False
        
        return True
    
    def extract_filename(self, url, response):
        """Extract filename from URL or headers"""
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        if not filename or '.' not in filename:
            content_type = response.headers.get('content-type', 'image/jpeg')
            extension = '.jpg'
            if 'png' in content_type:
                extension = '.png'
            elif 'gif' in content_type:
                extension = '.gif'
            elif 'webp' in content_type:
                extension = '.webp'
            filename = f"downloaded_image{extension}"
        
        # Clean filename
        filename = "".join(c for c in filename if c.isalnum() or c in('.-_'))
        return filename
    
    def download_single_image(self, url):
        """Download a single image"""
        try:
            print(f"\n🔗 Connecting to: {url}")
            
            headers = {
                'User-Agent': 'UbuntuImageFetcher/1.0 (Learning Tool)'
            }
            
            response = requests.get(url, headers=headers, timeout=15)
            response.raise_for_status()
            
            if not self.is_safe_to_download(response):
                return False
            
            content = response.content
            content_hash = hashlib.md5(content).hexdigest()
            
            if content_hash in self.downloaded_hashes:
                print("ℹ️  Image already exists")
                return True
            
            filename = self.extract_filename(url, response)
            filepath = os.path.join(self.download_dir, filename)
            
            # Ensure unique filename
            counter = 1
            original_filepath = filepath
            while os.path.exists(filepath):
                name, ext = os.path.splitext(original_filepath)
                filepath = f"{name}_{counter}{ext}"
                counter += 1
            
            with open(filepath, 'wb') as f:
                f.write(content)
            
            self.downloaded_hashes.add(content_hash)
            file_size_kb = len(content) / 1024
            
            print(f"✅ Successfully fetched: {filename}")
            print(f"💾 Saved to: {filepath}")
            print(f"📊 Size: {file_size_kb:.1f} KB")
            
            return True
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection error: {e}")
            return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print("\"I am because we are\" - Ubuntu Philosophy")
    print("=" * 60)
    
    fetcher = UbuntuImageFetcher()
    os.makedirs(fetcher.download_dir, exist_ok=True)
    
    while True:
        print("\nChoose an option:")
        print("1. Download a single image")
        print("2. Download multiple images")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            url = input("\nEnter image URL: ").strip()
            if url:
                fetcher.download_single_image(url)
            else:
                print("❌ Please enter a valid URL")
                
        elif choice == '2':
            print("\nEnter URLs (one per line). Empty line to finish:")
            urls = []
            while True:
                url = input().strip()
                if not url:
                    break
                urls.append(url)
            
            if urls:
                successful = 0
                for url in urls:
                    if fetcher.download_single_image(url):
                        successful += 1
                print(f"\n📊 Summary: {successful}/{len(urls)} images downloaded")
            else:
                print("❌ No URLs provided")
                
        elif choice == '3':
            print("\n🙏 Thank you for using Ubuntu Image Fetcher")
            print("Connection strengthened. Community enriched.")
            break
            
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    main()
