import unittest
from PIL import Image
from rounder.main import round_corners

class TestRounder(unittest.TestCase):
    def test_round_corners_size(self):
        # Create a dummy image
        width, height = 100, 100
        img = Image.new('RGBA', (width, height), (255, 0, 0, 255))

        radius = 20
        rounded_img = round_corners(img, radius)

        # Check if the size remains the same
        self.assertEqual(rounded_img.size, (width, height))

        # Check if the corners are transparent
        # Top-left corner (0,0) should be transparent
        self.assertEqual(rounded_img.getpixel((0, 0))[3], 0)

        # Center (50, 50) should be opaque
        self.assertEqual(rounded_img.getpixel((50, 50))[3], 255)

if __name__ == '__main__':
    unittest.main()
