import time

class TestDownload:
    
    def test_download_sbis_plugin(self, main_page): 
        download_page = main_page.open_download_page()
        time.sleep(1)
        
        download_page.open_onec_section()
        time.sleep(1)
        
        file_path = "Sbis1C_UF.epf"
        downloaded_file = download_page.download_file(file_path)
        time.sleep(2)
        assert downloaded_file.exists(), f"Файл не был скачан"
        
        file_size = downloaded_file.stat().st_size
        
        size_mb = round(file_size / (1024 * 1024),2)  # 1 МБ = 1024 * 1024 байт
    
        assert size_mb == 4.49 
        
        downloaded_file.unlink()
        
    
            