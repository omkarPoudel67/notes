### What is the difference between writing 'appname' inside the apps list and 'appname.apps.AppConfig'
Writing just `'main'` is fine **if you're not customizing anything** in your app's `apps.py`. Django will automatically use the default configuration.

##### When should you use `'main.apps.MainConfig'`?

You should use the full path **if**:

- You've customized the `MainConfig` class (e.g., overriding `ready()` to load signals or startup logic).
    
- You need to set specific app-level configuration.
    
- You're using third-party apps or features that look for custom app configs.
