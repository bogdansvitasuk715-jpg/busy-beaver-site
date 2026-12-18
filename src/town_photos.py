"""Town hero photos in images/towns/<slug>.webp (plus a -960 version for phones).

Each one is a real photo of that town from Wikimedia Commons, under a license that allows
commercial use (CC0, public domain, CC BY or CC BY-SA). CC BY / BY-SA photos need the credit
line, which build.py prints in the corner of the photo. A town without an entry here falls
back to the shared aerial photo.
"""

TOWN_PHOTOS = {
    'lexington-ky': {"title": "Lexington skyline", "author": "Runner1928", "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0", "source_url": "https://commons.wikimedia.org/wiki/File:Lexington_skyline.jpg", "site": "Wikimedia Commons"},
    'nicholasville-ky': {"title": "Main Street in Nicholasville", "author": "Nyttend", "license": "Public domain", "license_url": "", "source_url": "https://commons.wikimedia.org/wiki/File:Main_Street_in_Nicholasville.jpg", "site": "Wikimedia Commons"},
    'georgetown-ky': {"title": "Downtown Georgetown Kentucky", "author": "FloNight (Sydney Poore) and Russell Poore", "license": "CC BY-SA 3.0", "license_url": "https://creativecommons.org/licenses/by-sa/3.0", "source_url": "https://commons.wikimedia.org/wiki/File:Downtown_Georgetown_Kentucky.JPG", "site": "Wikimedia Commons"},
    'versailles-ky': {"title": "North Main St, Versailles, KY 2017 jeh", "author": "Jim.henderson", "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0", "source_url": "https://commons.wikimedia.org/wiki/File:North_Main_St,_Versailles,_KY_2017_jeh.jpg", "site": "Wikimedia Commons"},
    'winchester-ky': {"title": "Buildings — Winchester, Kentucky", "author": "Christopher L. Riley", "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0", "source_url": "https://commons.wikimedia.org/wiki/File:Buildings_%E2%80%94_Winchester,_Kentucky.jpg", "site": "Wikimedia Commons"},
    'richmond-ky': {"title": "Main st", "author": "Kentuckytradingpost", "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0", "source_url": "https://commons.wikimedia.org/wiki/File:Main_st.jpg", "site": "Wikimedia Commons"},
    'paris-ky': {"title": "Main Street, Paris, Kentucky", "author": "Warren LeMay from Cullowhee, NC, United States", "license": "CC0", "license_url": "http://creativecommons.org/publicdomain/zero/1.0/deed.en", "source_url": "https://commons.wikimedia.org/wiki/File:Main_Street,_Paris,_Kentucky_(48340182367).jpg", "site": "Wikimedia Commons"},
    'danville-ky': {"title": "Boyle County Courthouse, Danville", "author": "w_lemay", "license": "CC BY-SA 2.0", "license_url": "https://creativecommons.org/licenses/by-sa/2.0", "source_url": "https://commons.wikimedia.org/wiki/File:Boyle_County_Courthouse,_Main_Street_and_4rd_Street,_Danville,_KY_-_52001222025.jpg", "site": "Wikimedia Commons"},
    'frankfort-ky': {"title": "Kentucky State Capitol and Floral Clock", "author": "Joseph Gage from Yorkville, IL, USA", "license": "CC BY-SA 2.0", "license_url": "https://creativecommons.org/licenses/by-sa/2.0", "source_url": "https://commons.wikimedia.org/wiki/File:20220818-DSC03692_(52364271064).jpg", "site": "Wikimedia Commons"},
    'lawrenceburg-ky': {"title": "Dowling House in Lawrenceburg", "author": "Nyttend", "license": "Public domain", "license_url": "", "source_url": "https://commons.wikimedia.org/wiki/File:Dowling_House_in_Lawrenceburg.jpg", "site": "Wikimedia Commons"},
    'berea-ky': {"title": "BooneTavernBerea", "author": "Parkerdr", "license": "CC BY-SA 3.0", "license_url": "https://creativecommons.org/licenses/by-sa/3.0", "source_url": "https://commons.wikimedia.org/wiki/File:BooneTavernBerea.jpg", "site": "Wikimedia Commons"},
    'mount-sterling-ky': {"title": "Downtown Mount Sterling, Kentucky", "author": "Publichall", "license": "Public domain", "license_url": "", "source_url": "https://commons.wikimedia.org/wiki/File:Downtown_Mount_Sterling,_Kentucky.JPG", "site": "Wikimedia Commons"},
    'louisville-ky': {"title": "Downtown Louisville at Dusk", "author": "Scott Oves", "license": "CC BY 2.0", "license_url": "https://creativecommons.org/licenses/by/2.0", "source_url": "https://commons.wikimedia.org/wiki/File:Downtown_Louisville_at_Dusk.jpg", "site": "Wikimedia Commons"},
    'harrodsburg-ky': {"title": "Main Street — Harrodsburg, Kentucky", "author": "Christopher L. Riley", "license": "CC BY-SA 4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0", "source_url": "https://commons.wikimedia.org/wiki/File:Main_Street_%E2%80%94_Harrodsburg,_Kentucky.jpg", "site": "Wikimedia Commons"},
}
