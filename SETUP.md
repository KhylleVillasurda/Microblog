# Setup

This is mostly note to myself when I forgot.
Do note that you need python for this so download it(obviously).

 1. If virtual environment is not setup, or
 your venv folder isn't there it means its not setup yet.
```bash
    python3 -m venv venv
```
2. Now let us tell the system that we want to use the virtual environment so that we can start to run the code.
```bash
    source venv/bin/activate
```

You should be in the virtual environment by now. The terminal
should indicate (venv) around there somewhere :>.

3. Now installing flask with the terminal

```bash
    pip install flask
```

If that doesn't work on our code it means the python has the latest update of flask that this code can no longer support.

So we have to specify the installation, but if you have installed it by chance and ran it with errors then run this command which should uninstall flask.

```bash
    pip uninstall flask
```

Now we specify the flask version as what the tutorial suggested.

```bash
    pip install "flask<3" "werkzeug<3"
```

Then by now you should be set.

4. Now you run the app.
```bash
    flask run
```

---

# Troubleshooting

Although there is a troubleshooting from the previous content,
I will be noting down what the tutorial says so that it'll convenient.

### Port Taken? Erorrs?
Run the the flask in the different port:
```bash
    flash run --port 5001
```
