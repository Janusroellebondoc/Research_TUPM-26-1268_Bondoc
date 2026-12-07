AIP-01: Analysis of AI Model Inference Latency Spikes Using Engineering Data Analytics

Author: Janus Roelle Bondoc
Student Number: TUPM-26-1268
Institution: Technological University of the Philippines

Abstract

This study examines AI model response-time patterns using the BurstGPT dataset. The project focuses on identifying unusually long response times and examining records associated with ChatGPT and GPT-4. A Python-based data processing pipeline was developed to clean and transform the dataset, followed by statistical analysis and visualization. The processed dataset contains 2,161,220 valid records. The results show an average observed response time of 6,097.61 milliseconds, a median of 2,000 milliseconds, a minimum of 1,000 milliseconds, a maximum of 714,000 milliseconds, and a 95th percentile of 26,000 milliseconds. A total of 106,683 observations were classified as latency spikes. These findings demonstrate how data analytics can help identify unusual response-time patterns in AI workload data.

Keywords— Artificial Intelligence, Response Latency, BurstGPT, Data Analytics, Performance Metrics.

I. INTRODUCTION

Artificial intelligence models are widely used in applications that require timely and reliable responses. However, response times may vary depending on factors such as request size, workload, and the serving system. Longer response times can affect user experience and application performance.

This project investigates AI response-time spikes using the BurstGPT dataset, a publicly available dataset containing real-world workload traces from AI model services [1], [2]. It applies data cleaning, statistical analysis, and visualization to examine response-time patterns and the distribution of records across different models.

The main objective is to develop an Engineering Data Analytics Web Application that processes AI workload data and presents its performance metrics through a dashboard. The project also aims to identify unusually long response times using a percentile-based threshold.

II. METHODOLOGY

A. Dataset

This study uses the BurstGPT dataset, which contains records of AI model interactions and workload activity [1], [2]. The dataset includes fields such as timestamps, model names, elapsed time, request tokens, response tokens, and log types.

The original CSV file was processed into a standardized file named "inference_latency.csv". The resulting dataset contains 2,161,220 records that passed the processing checks, while 2,794,838 records were skipped.

B. Data Processing

Python was used to clean and transform the original dataset. The processing procedure included checking the required columns, validating numerical values, and skipping records that did not pass the processing checks.

The elapsed time values were converted from seconds to milliseconds. The processed dataset contains six columns: request ID, timestamp, model name, workload group, input size, and latency in milliseconds. The request IDs were generated during processing to identify individual records.

C. Statistical Analysis

The study calculated the average latency, median latency, minimum latency, maximum latency, and 95th percentile. The average and median were used to describe the typical response-time behavior of the dataset. The 95th percentile was used as the threshold for identifying latency spikes. Measurements greater than this threshold were classified as latency spikes.

D. Data Visualization

Pandas and Matplotlib were used for data analysis and visualization [3], [4]. Three static graphs and two animated visualizations were developed. These visualizations present latency distribution, model record comparisons, and changes in response latency across the dataset timestamps.

E. Web Application Development

A Flask-based web application was developed to present the research results. The dashboard displays performance metrics, static graphs, and animated visualizations. HTML and CSS were used to structure and style the web pages, while Python handled the data processing and application logic.

III. RESULTS AND DISCUSSION

A. Dataset Processing Results

The data processing pipeline examined a total of 4,956,058 records from the original dataset. Of these, 2,161,220 records passed the processing checks, while 2,794,838 records were skipped. The processed data was saved as "inference_latency.csv" for further analysis.

B. Latency Performance Results

The statistical analysis produced the following results.

TABLE I. LATENCY PERFORMANCE METRICS

Performance Metric| Result
Valid records| 2,161,220
Average latency| 6,097.61 ms
Median latency| 2,000 ms
Minimum latency| 1,000 ms
Maximum latency| 714,000 ms
95th percentile| 26,000 ms
Latency spikes| 106,683

The average observed response time was 6,097.61 milliseconds, while the median was 2,000 milliseconds. The higher average indicates that some unusually long response times increased the overall mean. The maximum observed response time reached 714,000 milliseconds, showing that some records had considerably longer response times.

The 95th-percentile value was 26,000 milliseconds. This value was used as the threshold for identifying latency spikes.

C. Model Distribution

The processed dataset contains records from two model categories.

TABLE II. NUMBER OF RECORDS PER MODEL

Model| Number of Records
ChatGPT| 1,709,488
GPT-4| 451,732

ChatGPT accounts for the larger portion of the processed records. This difference in record counts should be considered when interpreting comparisons between the two model categories. The number of records alone does not establish which model has better latency performance.

D. Latency Spike Analysis

A latency spike was defined as an observed response-time measurement greater than the 95th-percentile threshold of 26,000 milliseconds. Using the analysis script's calculation, 106,683 observations were classified as latency spikes.

These results indicate that response times vary considerably across the dataset. The static graphs and animations developed for the Flask dashboard help illustrate these variations and make unusually long response-time observations easier to examine.

E. Discussion

The findings demonstrate the importance of monitoring response times in AI applications. Although the median observed response time was 2,000 milliseconds, the average was 6,097.61 milliseconds and the maximum reached 714,000 milliseconds. This difference shows that some observations took substantially longer than the typical response time.

The model distribution also shows that the dataset contains more ChatGPT records than GPT-4 records. Therefore, a fair performance comparison should consider the number of observations and the distribution of response times for each model, rather than relying only on record counts.

An important limitation is that the dataset's elapsed-time measurement represents observed response duration. It should not be interpreted as an isolated measurement of model-only processing time. The results describe the available workload data and do not establish the specific cause of each long response time.

IV. CONCLUSION AND RECOMMENDATIONS

A. Conclusion

This project developed an Engineering Data Analytics Web Application focused on examining AI model response-time patterns and identifying latency spikes. Using the BurstGPT dataset, the project processed 2,161,220 valid records and calculated performance metrics, including average latency, median latency, minimum latency, maximum latency, and the 95th percentile.

The analysis identified 106,683 latency spikes based on observations exceeding the 95th-percentile threshold. Three static graphs and two data animations were developed to provide visual representations of response-time patterns and model record distributions.

Overall, the project demonstrates how data processing, statistical analysis, visualization, and web development can be combined to examine AI workload data. The results also highlight the importance of understanding measurement limitations when interpreting response-time performance.

B. Recommendations

Based on the findings, the following improvements are recommended:

1. Use additional datasets to examine AI response times under different workloads and conditions.
2. Monitor response-time measurements regularly to identify unusually long observations.
3. Include additional statistical measures, such as standard deviation.
4. Improve the dashboard by adding filters for model categories and workload types.
5. Use more detailed measurements to distinguish total response duration from model processing time.
6. Investigate possible factors associated with long response times using additional workload and system information.

REFERENCES

[1] Y. Wang, Y. Chen, Z. Li, X. Kang, Y. Fang, Y. Zhou, Y. Zheng, Z. Tang, X. He, R. Guo, X. Wang, Q. Wang, A. C. Zhou, and X. Chu, “BurstGPT: A Real-World Workload Dataset to Optimize LLM Serving Systems,” in Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD ’25), 2025, doi: 10.1145/3711896.3737413.

[2] HPMLL, “BurstGPT: A ChatGPT and GPT-4 Workload Trace Dataset,” GitHub repository. [Online]. Available: https://github.com/HPMLL/BurstGPT

[3] The pandas Development Team, “pandas Documentation.” [Online]. Available: https://pandas.pydata.org/pandas-docs/stable/

[4] Matplotlib Development Team, “Matplotlib Documentation.” [Online]. Available: https://matplotlib.org/stable/