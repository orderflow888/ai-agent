from functions.get_files_info import get_files_info


print("Result for example directory:")
print(get_files_info("calculator", "."))

print("Result for example directory:")
print(get_files_info("calculator", "pkg"))

print("Result for example directory:")
print(get_files_info("calculator", "/bin"))

print("Result for example directory:")
print(get_files_info("calculator", "../"))