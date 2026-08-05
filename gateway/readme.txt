Start the server by opening up a WSL instance and running: 

            python3 -u -m gateway.server

you should see something look like this: 
==================================================
 Joe's Trading Platform
 Trading Gateway
==================================================
Listening on 127.0.0.1:9000
Waiting for incoming connections...
==================================================

Then on another WSL instance run: 

        nc -v 127.0.0.1 9000

This will connect you to the server
