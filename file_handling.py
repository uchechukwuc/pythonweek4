import os

def process_file_with_error_handling():
  """
  Reads from a file, converts content to uppercase, and writes to a new file.
  Includes error handling for missing files.
  """
  input_filename = input("Please enter the name of the file to read: ")
  
  # Check if the file exists before attempting to open it.
  if not os.path.exists(input_filename):
    print(f"Error: The file '{input_filename}' was not found.")
    return
  
  try:
    # Read the content from the input file.
    with open(input_filename, 'r') as file:
      content = file.read()
      print(f"\nSuccessfully read content from '{input_filename}'.")
      
    # Convert the content to uppercase.
    modified_content = content.upper()
    print("Content converted to uppercase.")
    
    # Create the output filename.
    name, extension = os.path.splitext(input_filename)
    output_filename = f"{name}_uppercase{extension}"
    
    # Write the modified content to the new file.
    with open(output_filename, 'w') as file:
      file.write(modified_content)
      print(f"Successfully wrote modified content to '{output_filename}'.")
      
  except Exception as e:
    # Catch any other potential errors during file operations.
    print(f"An unexpected error occurred: {e}")

# Run the function
if __name__ == "__main__":
  process_file_with_error_handling()