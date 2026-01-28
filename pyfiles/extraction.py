import cadquery as cq
import pandas as pd
import os

def extract_step_info(file_path):
    try:

        # load file here

        #result is the actual 3d shape
        result = cq.importers.importStep(file_path)
        
        # bbox holds in x,y,z, min and max values which can 
        # completely encompass the object inside the step file

        bbox = result.val().BoundingBox()

        data = {
            "filename": os.path.basename(file_path),
            "x_len": round(bbox.xlen, 2),
            "y_len": round(bbox.ylen, 2),
            "z_len": round(bbox.zlen, 2),
            "volume": round(result.val().Volume(), 2),
            "area": round(result.val().Area(), 2)
        }
        return data
    
    except Exception as e:
        print(f"Error processing {file_path} : {e}")
        return None
    

if __name__ == "__main__":

    test_file = r"C:\Users\Adi\Documents\step-files-dataset\00000000\00000000_290a9120f9f249a7a05cfe9c_step_000.step"
    if os.path.exists(test_file):
        info = extract_step_info(test_file)
        print("--- Extracted Feature Vector ---")
        print(info)
    else:
        print("File not found! Make sure to put a .step file in this folder.")
