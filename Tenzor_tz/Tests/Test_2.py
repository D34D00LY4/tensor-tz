import time

class Test2:
    
    def test_region_change(self, contacts_page):
        
        initial_region = contacts_page.get_current_region()
        assert initial_region == "Республика Башкортостан", f"Начальный регион неверный: {initial_region}"
        assert contacts_page.get_partners_list() is not None, "Список партнеров не найден"
        
        initial_city = contacts_page.get_city_text()
        contacts_page.change_region()
        time.sleep(1)
        
        new_region = contacts_page.get_current_region()
        assert new_region == "Камчатский край", f"Новый регион неверный: {new_region}"
        assert contacts_page.get_partners_list() is not None, "Список партнеров не найден после смены региона"
        
        new_city = contacts_page.get_city_text()
        assert initial_city != new_city, f"Город не изменился: {initial_city} == {new_city}"