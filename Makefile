TAG=$(USERNAME)/hello-world-printer:$(TAGNAME)

deps:
	pip install -r requirements.txt; \
	pip install -r test_requirements.txt

lint:
	flake8 hello_world test

run:
	python main.py

.PHONY: test
test:
	PYTHONPATH=. pytest --verbose -s

test_smoke:
	curl -s -o /dev/null -w "%{http_code}\n" --fail 127.0.0.1:5000

docker_build:
	docker build -t hello-world-printer .

docker_run: docker_build
	docker run \
		--name hello-world-printer-dev \
		-p 5000:5000 \
		-d hello-world-printer

docker_push: docker_build
	@set -e; \
	trap 'docker logout' EXIT; \
	echo "$${DOCKER_PASSWORD}" | docker login --username $(USERNAME) --password-stdin; \
	docker tag hello-world-printer $(TAG); \
	docker push $(TAG)