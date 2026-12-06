import pefile

sample = "Procmon.exe"

pe = pefile.PE(sample)

print("Entry Point:",
      hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))

print("Image Base:",
      hex(pe.OPTIONAL_HEADER.ImageBase))

print("\nImported DLLs and Functions:")

for entry in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
    print(entry.dll.decode())

    for imp in entry.imports[:5]:
        if imp.name:
            print(" -", imp.name.decode())
        else:
            print(" - Imported by ordinal")

pe.close()
