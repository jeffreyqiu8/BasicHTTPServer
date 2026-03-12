# Import required modules for HTTP server, JSON handling, logging, and URL parsing
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import logging
from urllib.parse import urlparse

# Configure logging to display timestamps, log level, and messages
# This will show all INFO level and above messages in the console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Custom request handler class that processes incoming HTTP requests
class SimpleHandler(BaseHTTPRequestHandler):
    
    def log_message(self, format, *args):
        """Override the default logging to use our configured logger"""
        logger.info("%s - %s" % (self.address_string(), format % args))
    
    def send_json_response(self, data, status=200):
        """
        Helper method to send JSON responses
        - Sets the HTTP status code
        - Sets Content-Type header to application/json
        - Converts Python dict to JSON and sends it
        """
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def do_GET(self):
        """
        Handle all GET requests
        Routes requests to different endpoints based on the URL path
        """
        # Parse the URL to extract just the path (ignoring query parameters)
        path = urlparse(self.path).path
        
        # Route: Home endpoint - returns a welcome message
        if path == '/':
            self.send_json_response({'message': 'Welcome to the API'})
        
        # Route: Health check endpoint - useful for monitoring
        elif path == '/health':
            self.send_json_response({'status': 'healthy'})
        
        # Route: Users endpoint - returns a list of users
        elif path == '/users':
            self.send_json_response({'users': ['Alice', 'Bob', 'Charlie']})
        
        # Default: Return 404 for any unrecognized paths
        else:
            self.send_json_response({'error': 'Not found'}, 404)

    def do_POST(self):
        """
        Handle all POST requests
        Reads the request body and processes JSON data
        """
        # Parse the URL path
        path = urlparse(self.path).path
        
        # Route: Echo endpoint - returns whatever JSON you send to it
        if path == '/echo':
            # Get the size of the request body from headers
            content_length = int(self.headers.get('Content-Length', 0))
            
            # Read the request body
            body = self.rfile.read(content_length)
            
            try:
                # Try to parse the body as JSON
                data = json.loads(body)
                # Send it back wrapped in an 'echo' field
                self.send_json_response({'echo': data})
            except json.JSONDecodeError:
                # If JSON is invalid, return a 400 Bad Request error
                self.send_json_response({'error': 'Invalid JSON'}, 400)
        
        # Default: Return 404 for any unrecognized paths
        else:
            self.send_json_response({'error': 'Not found'}, 404)

def run_server(host='localhost', port=8000):
    """
    Initialize and start the HTTP server
    - Creates server instance with specified host and port
    - Logs startup information and available routes
    - Runs indefinitely until stopped with Ctrl+C
    """
    # Create a tuple with host and port for the server address
    server_address = (host, port)
    
    # Create the HTTP server instance with our custom handler
    httpd = HTTPServer(server_address, SimpleHandler)
    
    # Log server startup information
    logger.info(f'Starting server on http://{host}:{port}')
    logger.info('Available routes:')
    logger.info('  GET  / - Welcome message')
    logger.info('  GET  /health - Health check')
    logger.info('  GET  /users - List users')
    logger.info('  POST /echo - Echo JSON back')
    
    # Start the server and keep it running (blocks here until interrupted)
    httpd.serve_forever()

# Entry point: only run if this file is executed directly (not imported)
if __name__ == '__main__':
    run_server()
