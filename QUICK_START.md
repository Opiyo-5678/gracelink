# QUICK START GUIDE
## Grace Link Springs of Hope Website

### What You Have

A complete, professional Django website with:
- ✅ Homepage with hero slider
- ✅ About Us page
- ✅ Programs management system
- ✅ Blog/News system
- ✅ Photo & Video Gallery
- ✅ Impact Stories
- ✅ Volunteer registration
- ✅ Contact form
- ✅ Full Django admin panel
- ✅ Professional design with your logo colors
- ✅ Mobile responsive
- ✅ MySQL database support

### Installation Steps (5 Minutes)

**1. Install Python & MySQL**
   - Download Python 3.10+ from python.org
   - Install MySQL from mysql.com
   - Verify: Open terminal and type `python --version` and `mysql --version`

**2. Extract Project**
   - Unzip the gracelink_website folder to your Desktop or Documents

**3. Open Terminal/Command Prompt**
   ```bash
   cd path/to/gracelink_website
   ```

**4. Create Virtual Environment**
   ```bash
   python -m venv venv
   ```

**5. Activate Virtual Environment**
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

**6. Install Requirements**
   ```bash
   pip install -r requirements.txt
   ```

**7. Setup MySQL Database**
   - Open MySQL and run:
   ```sql
   CREATE DATABASE gracelink_db CHARACTER SET utf8mb4;
   ```
   
   - Edit `gracelink/settings.py` lines 48-54 with your MySQL username and password

**8. Create Database Tables**
   ```bash
   python manage.py migrate
   ```

**9. Create Admin Account**
   ```bash
   python manage.py createsuperuser
   ```
   - Enter username, email, and password

**10. Run the Website**
   ```bash
   python manage.py runserver
   ```

**11. Open Browser**
   - Go to: `http://127.0.0.1:8000`
   - Admin: `http://127.0.0.1:8000/admin`

### Adding Content (First Steps)

1. **Login to Admin** (`/admin`)
   
2. **Add Impact Statistics** (Shows on homepage)
   - Go to "Impact Statistics"
   - Click "Add Impact Statistic"
   - Enter value (e.g., "100+") and label (e.g., "Children Supported")

3. **Add a Program**
   - Go to "Programs"
   - Click "Add Program"
   - Fill in name, description, upload image
   - Mark as "Featured" to show on homepage

4. **Add a Blog Post**
   - Go to "Blog Posts"
   - Click "Add Blog Post"
   - Write content, upload image
   - Mark as "Published"

5. **Add Gallery Images**
   - Go to "Gallery Images"
   - Upload photos with descriptions

### Common Commands

- **Start server**: `python manage.py runserver`
- **Create admin**: `python manage.py createsuperuser`
- **Update database**: `python manage.py migrate`
- **Collect static files**: `python manage.py collectstatic`

### Getting Help

**Email**: graspecenter@gmail.com
**Phone**: +254 725 758 842 / +254 739 789 026

### File Structure

```
gracelink_website/
├── manage.py           ← Run this to start server
├── requirements.txt    ← Dependencies list
├── gracelink/         ← Main settings
├── core/              ← Homepage, About, Contact
├── programs/          ← Programs management
├── blog/              ← News & Blog
├── gallery/           ← Photos, Videos, Stories
├── volunteers/        ← Volunteer forms
├── static/            ← CSS, JS, Images
│   └── images/
│       └── logo.jpg   ← Your logo
└── templates/         ← HTML files
```

### Next Steps

1. Add your photos to the admin panel
2. Create your programs (GRASP, Elderly Care, etc.)
3. Write your first blog post
4. Add team members
5. Update contact information in templates/base.html

### Tips

- Always backup your database before major changes
- Test on local computer before deploying to internet
- Keep your SECRET_KEY secure
- Use strong passwords for admin accounts

---

**Need More Help?** See the full README.md for detailed documentation.
