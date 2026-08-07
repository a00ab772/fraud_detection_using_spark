# Real-Time Financial Transaction Fraud Detection with Spark

## Problem Definition

A payment platform processes millions of transactions per second.

The objective is to identify fraudulent transactions in real time by analyzing suspicious patterns (for example, multiple transactions from different geographical locations within a very short time window for the same credit card).

The detection logic that we will use is quite simple and intuitive: We will group by card in 5-minute windows and count distinct cities; if we get a result greater than 2,
then this is a fraud, because a person cannot travel from one city to another in 5 minutes and connect in two ATMs at the same time.

## Solution with Apache Spark

Spark Structured Streaming is used along with time windows and aggregations to detect if a user makes more than 3 transactions within a 5-minute interval from different cities.

## Pre-requisites

º Install JDK version 17 or higher

```shell
C:\Users\user>java --version
openjdk 17.0.20 2026-07-21
OpenJDK Runtime Environment Temurin-17.0.20+8 (build 17.0.20+8)
OpenJDK 64-Bit Server VM Temurin-17.0.20+8 (build 17.0.20+8, mixed mode, sharing)
```

Eclipse Temurin is recommended over other options for several key reasons in development and Big Data ecosystems like Apache Spark:

► Free and Open Source: It is completely free with no restrictive commercial licensing fees for development or production use, unlike some commercial distributions of Oracle JDK.

► Industry Standard: It is the official and most widely adopted OpenJDK distribution, thoroughly tested and recommended by the community for enterprise environments, servers, and development tools.

► Stability and Long-Term Support (LTS): Versions like JDK 17 feature long-term support, ensuring stable and predictable security updates for years.

► Full Compatibility with Spark: Apache Spark and its underlying JVM-based dependencies are optimized to run seamlessly without compatibility issues on pure OpenJDK distributions like Temurin.

º Install a pyspark version which is compatible with your python version; you can choose the latest: 

```shell
uv pip install --upgrade pyspark

PS C:\Users\user\Documents\PycharmProjects\fraud_detection_spark> uv pip install --upgrade pyspark
Resolved 2 packages in 2m 09s
      Built pyspark==4.2.0                                                                                                                                                                                                          Prepared 2 packages in 16.11s
Uninstalled 2 packages in 79ms
Installed 2 packages in 281ms
 - py4j==0.10.9
 + py4j==0.10.9.9
 - pyspark==3.0.3
 + pyspark==4.2.0
```

º Then sync the packages to avoid any version incompatibilities:

```shell
PS C:\Users\user\Documents\PycharmProjects\fraud_detection_spark> uv sync
Resolved 3 packages in 6ms
      Built fraud-detection-spark @ file:///C:/Users/user/Documents/PycharmProjects/fraud_detection_spark                                                                                                                         Prepared 1 package in 21ms
Installed 3 packages in 314ms
 ~ fraud-detection-spark==0.1.0 (from file:///C:/Users/user/Documents/PycharmProjects/fraud_detection_spark)
 - py4j==0.10.9
 + py4j==0.10.9.9
 - pyspark==3.0.3
 + pyspark==4.2.0
 - pyspark-stubs==3.0.0.post3
```

## Run the test

![img.png](images/RunTest.png)

![img.png](images/TestResult.png)