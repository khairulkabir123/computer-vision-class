import cv2

# reading image
# Note: Using 'r' prefix for a raw string to prevent Windows path backslash escape errors
img = cv2.imread(r"Day 2/resource/img1.png")
print(img)
