### Brands API

The project uses Ollama for the LLM provider to avoid external dependencies and the need for an active account and API key for a cloud LLM provider. Ensure Ollama is installed. 

Poetry is used for dependency management. 
Install Python dependencies with: 

```
$ poetry install
```

Copy `.example.env` to `.env` and set the environment variables required.


Ensure PostgreSQL is installed.
Alembic is used for migrations. 
Note: env.py is auto-generated, but with a modification to use environment variables for the connection string. 

Note that Alembic does not create the overall database; create database 'brands' first. 

Run the first migration with: 

```
$ alembic revision --autogenerate -m "create brands table"

$ alembic upgrade head
```

Run the API locally with auto-reload for development: 

```
$ fastapi run api.py --reload
```

Access OpenAPI docs at: 

```
http://localhost:8000/docs 
```

Sample request to the endpoint with a sample of brand text: 

```
POST http://localhost:8000/brands
{
    "name":"brand 1",
    "text": "Tired of tangled headphones? Our new wireless earbuds deliver crystal-clear sound. Shop now!"
}

```

Run linting with: 
```
$ flake8
```

### Future Work

Some future improvements are listed as TODOs. 
Further improvements: 
* Add logging and remove print() calls, add configurable log levels. 
* Add more error handling (e.g. if dependencies are down)
* Add test coverage with unittest
* Add functional tests with a deterministic mock LLM server
* Add a code coverage tool (coverage.py) to generate reports 
* Look into more standardized JSON parsing from LLMs. 
* Add a Dockerfile for deployment 
* Add docker-compose script to load deps with one command; currently assume Postgres and Ollama are installed. 
