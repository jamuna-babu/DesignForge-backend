from io import BytesIO
import base64

def convert_to_base64(pil_image):
    img_byte_arr = BytesIO()
    pil_image.save(img_byte_arr, format='PNG')  # Specify the desired image format
    # 3. Get the binary data from the BytesIO object
    img_bytes = img_byte_arr.getvalue()
    # 4. Encode the binary data to Base64
    encoded_image_bytes = base64.b64encode(img_bytes)
    # 5. Decode the Base64 byte string to a UTF-8 string
    base64_string = encoded_image_bytes.decode('utf-8')
    return base64_string

