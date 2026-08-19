HTTP Status Code:

200 OK –>The request was successful. no new resource created.

201-Created –> A new resource was successfully created.

400-Bad Request –> Something is wrong with the data sent by the client eg:missing or invalid.

401-Unauthorized –> The user is not properly authenticated.eg:login token is missing or invalid.

403-Forbidden –>authenticated, but they don't have permission to access that resource.

404-Not Found –>The requested page, API endpoint or resource could not be found.

405-Method Not Allowed –>The endpoint exists, but the HTTP method being used is not allowed. Eg:using POST when only GET is supported.

409-Conflict->The request conflicts with existing data. eg:trying to register with an email that is already registered.

500-Internal Server Error –> Something unexpected went wrong on the server.

503-Service Unavailable –> The server is temporarily unavailable or under maintenance.