import unittest
import os
import subprocess
import sys

class TestStatScripts(unittest.TestCase):
    
    def setUp(self):
        """Test ortamını hazırla."""
        self.root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.src_dir = os.path.join(self.root_dir, 'src')

    def test_requirements(self):
        """Kütüphanelerin (numpy, pandas, scipy) import edilebilirliğini doğrular."""
        try:
            import numpy
            import pandas
            import scipy
            import matplotlib
        except ImportError as e:
            self.fail(f"Kütüphane eksik: {e}")

    def run_script(self, script_name):
        """Bir Python scriptini subprocess ile çalıştırır ve çıkış kodunu kontrol eder."""
        script_path = os.path.join(self.src_dir, script_name)
        
        # Dosya var mı?
        self.assertTrue(os.path.exists(script_path), f"Script bulunamadı: {script_name}")
        
        # Çalıştır
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True
        )
        
        # Hata varsa, stderr'i göster
        if result.returncode != 0:
            print(f"\n--- {script_name} STDERR ---\n{result.stderr}")
            
        self.assertEqual(result.returncode, 0, f"{script_name} hata ile sonlandı.")

    def test_01_latency_analysis(self):
        self.run_script('01_latency_analysis.py')

    def test_02_server_reliability(self):
        self.run_script('02_server_reliability.py')

    def test_03_ab_testing(self):
        self.run_script('03_ab_testing.py')

if __name__ == '__main__':
    unittest.main()
