# =====================================
# Week 2 - Docker + Makefile + Nginx Dependency Automation
# =====================================

.PHONY: run _dep clean

# run depends on _dep (pull first, then build & run)
run: _dep
	docker build -t nginx-dep-task:v1 .
	docker run --name nginx-dep-task -d -p 8080:80 nginx-dep-task:v1
	curl -fsS http://localhost:8080/ || true

# _dep: pull base image
_dep:
	docker pull nginx:stable-alpine3.21

# clean: remove container & image
clean:
	- docker rm -f nginx-dep-task >/dev/null 2>&1 || true
	- docker rmi nginx-dep-task:v1 >/dev/null 2>&1 || true

