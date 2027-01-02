# PTIT Code Archive

My programming exercises and coursework from the **Posts and Telecommunications Institute of Technology (PTIT)**. The archive covers five courses across Python, C++, Assembly, and Java. Each course keeps its own source files, build setup, and Git history.

## Courses

| Course | Language | Topics | Original history |
| --- | --- | --- | ---: |
| [Python](python/) | Python | Data types, lists, dictionaries, OOP, ICPC exercises | [318 commits](https://github.com/hoanganh1601/PTIT-Code-Archive/commits/aa5f144a1a747f24526a914905a9ebf1b7b0bdc1) |
| [Data Structures and Algorithms](data-structures-and-algorithms/) | C++ | Trees, graphs, dynamic programming, sorting and searching | [407 commits](https://github.com/hoanganh1601/PTIT-Code-Archive/commits/history-dsa-ptit) |
| [Discrete Math II](discrete-math-ii/) | C++ | Graph representations, connectivity, spanning trees | [51 commits](https://github.com/hoanganh1601/PTIT-Code-Archive/commits/history-discrete-math-ii) |
| [Computer Architecture](computer-architecture/) | Assembly | Arithmetic, loops, strings and console I/O | [3 commits](https://github.com/hoanganh1601/PTIT-Code-Archive/commits/history-computer-architecture) |
| [Object-Oriented Programming](oop-java/) | Java | Classes, object relationships, collections and file I/O | [278 commits](https://github.com/hoanganh1601/PTIT-Code-Archive/commits/history-oop-java) |

## Getting started

```shell
git clone https://github.com/hoanganh1601/PTIT-Code-Archive.git
cd PTIT-Code-Archive
```

Open a course folder and choose an exercise. To find a CODE PTIT problem by ID, search for its filename in Python or C++, or its lowercase package name in Java.

### Python coursework

The [Python guide](python/README.md) lists **299 CODE PTIT solutions** by problem ID and topic. Open the [three HTML files](python/docs/thuc-hanh/) locally to read the practice problems, examples and solutions.

### Java coursework

The [Java guide](oop-java/README.md) covers **258 CODE PTIT problem IDs** across seven topics. The [classroom index](oop-java/docs/classroom-index.md) maps practice problems to Java packages. Open the [five HTML files](oop-java/docs/thuc-hanh/) locally to read 42 exercises with examples and solutions.

Try [J04001](oop-java/Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/j04001/) with JDK 25 from the archive root. The program calculates the distance between `(0, 0)` and `(3, 4)` and prints `5.0000`.

```shell
echo "1 0 0 3 4" | java oop-java/Basic/src/main/java/ptit/code/khai_bao_lop_va_doi_tuong/j04001/Main.java
```

For Maven and IntelliJ IDEA, open [`oop-java/Basic/pom.xml`](oop-java/Basic/pom.xml). The Java guide explains how to supply input files and run `HELLOJAR` with the external library provided for that exercise.

## History and licensing

The history links above show each course's original commits through its latest import. The [first Python import](https://github.com/hoanganh1601/PTIT-Code-Archive/commits/history-python-ptit) is also available under the original tag. GitHub's folder history starts at the new path, so use the history links to browse earlier changes.

The Data Structures and Algorithms coursework retains its [MIT license](data-structures-and-algorithms/LICENSE).
