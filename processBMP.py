from PIL import Image
import numpy as np

def process_bmp(input_path, output_path):
    # Load the BMP image
    image = Image.open(input_path).convert("RGB")
    image_array = np.array(image)
    
    rows, cols, _ = image_array.shape
    output_data = []

    for row in range(rows):
        row_data = []
        for col in range(cols):
            r, g, b = image_array[row, col]
            #print(r,g,b)
            if r > g and r > b:
                if b != 0:
                    row_data.append("1")  # Red is dominant
                else:
                    row_data.append("3") # Yellow is dominant
            elif g > r and g > b:
                row_data.append("2")  # Green is dominant
            #if yellow is dominant
            #elif r > 200 and g > 200 and b < 100:
                #row_data.append("3")
            else:
                row_data.append("0")  # Blue is dominant
                if r != 255:
                    print(r,g,b)
        output_data.append(" ".join(row_data))
    
    # Save to file
    with open(output_path, "w") as f:
        f.write("\n".join(output_data))
    
    print(f"Processing complete. Data saved to {output_path}")

# Example usage
if __name__ == "__main__":
    input_bmp = "testimage.bmp"  # Replace with your BMP file path
    output_txt = "output.txt"  # Replace with desired output file path
    process_bmp(input_bmp, output_txt)