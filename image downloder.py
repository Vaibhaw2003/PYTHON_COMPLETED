
import requests
import os

def download_image(url, save_folder="images"):
    # Create the save folder if it doesn't exist
    if not os.path.exists(save_folder):
        os.makedirs(save_folder)

    try:
        # Send a GET request to the URL
        response = requests.get(url)
        # Check if the request was successful
        if response.status_code == 200:
            # Extract the filename from the URL
            filename = os.path.join(save_folder, url.split("/")[-1])
            # Write the image content to a file
            with open(filename, "wb") as f:
                f.write(response.content)
            print("Image downloaded successfully. Saved as:", filename)
        else:
            print("Failed to download image. Status code:", response.status_code)
    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    image_url = input("Enter the URL of the image you want to download: ")
    download_image(image_url)
