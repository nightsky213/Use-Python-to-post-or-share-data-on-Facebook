# Facebook Post Automation with Python

This project demonstrates how to post data (text) to a **Facebook Page** using **Python** and the **Facebook Graph API**.

## 🚀 Steps to Run

1. Go to [Meta for Developers](https://developers.facebook.com/) and create an App.
2. Generate a **Page Access Token** with `pages_manage_posts` and `publish_pages` permissions.
   - Use the Graph API Explorer to test: https://developers.facebook.com/tools/explorer/
   - Get a **long-lived token** (valid for ~60 days).
3. Replace `YOUR_PAGE_ACCESS_TOKEN` and `YOUR_PAGE_ID` in `post_to_facebook.py`.
4. Install dependencies:
   ```bash
   pip install requests
   ```
5. Run the script:
   ```bash
   python post_to_facebook.py
   ```

If successful, the message will be posted to your **Facebook Page**.

## ⚠️ Note
- This works only with **Facebook Pages** (not personal profiles).  
- Make sure your token has the right permissions.  
- Keep your access token **private**.

