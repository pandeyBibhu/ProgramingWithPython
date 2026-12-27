name = "Bibhu"
experience = 10
browser = "Chrome"
print("Welcome " + name)
print("Name: %s, Experience: %d" % (name, experience))
print("User: {}, Browser: {}".format(name, browser))
print("Browser: {browser}, Environment: {env}".format(
 browser="Chrome", env="QA"
))
data = {"browser": "Chrome", "environment": "QA"}
print("Browser: {browser}, Env: {environment}".format_map(data))


print("\n========F String()===========\n")
browser = "Chrome"
environment = "QA"
message = f"Executing test on {browser} in {environment}"
print(message)
