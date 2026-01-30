import asyncio
from asyncio import create_task
import nest_asyncio; nest_asyncio.apply()
import playwright._impl._errors as playwright_errors
from playwright.sync_api import sync_playwright, ElementHandle, expect, Locator
from itertools import permutations
from time import sleep


chars = ['i', 'b']
chars += list(map(str.upper, chars))
chars += ['1', '2', '3', '4', '5', '6', '7', '8', '9']
perms = permutations(chars, 2)
# perms = (
#     ('i', 'b'),
#     ('i', 'B'),
#     ('I', 'b'),
#     ('I', 'B'),
# )


with sync_playwright() as pw:
    firefox = pw.firefox.launch(headless=True)
    context = firefox.new_context(viewport={"width": 1920, "height": 1080})
    page = context.new_page()
    
    for perm in perms:
        gf_id_first = ''.join(perm) 
        gf_id_known = '2ahw'
        gf_id = gf_id_first + gf_id_known

        # page.goto("https://gofile.io/d/IB2ahw")
        page.goto(f"https://gofile.io/d/{gf_id}")
        try:
            file_mang = page.locator('#filemanager_loading')
            file_list = page.locator("#filemanager_itemslist")
            file_alrt = page.locator("#filemanager_alert")
            

            t = 0.0
            while t < 5.0:
                t += 0.5
                if t > 5.0: raise TimeoutError
                if (file_list.is_visible()): break
                if (file_alrt.is_visible()): break
                sleep(0.5)
        except Exception as e:
            print(gf_id, e)
            continue
        
        if (file_list.is_visible()):
            files = page.locator("//a[contains(@class, 'item_open')]").element_handles()
            for file in files:
                file.inner_text()
                
            filenames = []
            for file in files:
                filenames.append(file.inner_text())
            print(gf_id, filenames)
        # else:
        #     print(gf_id, "SUM TING WONG")
            
        sleep(0.5)