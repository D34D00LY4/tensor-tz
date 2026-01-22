class Test1:
    
    def test_tensor_site_and_photos(self, main_page):
        contacts_page = main_page.open_contacts()
        tensor_page = contacts_page.go_to_tensor()
        tensor_page.open_about_page()
        assert tensor_page.check_photos_size(), "Размеры фотографий не совпадают"