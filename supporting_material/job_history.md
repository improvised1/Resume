# Capital One

## Current

??? Precise date of the Feature Flags - Experimentation reorg

### August 2024 (after 2.5 years) - Promoted to Principal Software Engineer / Principal Associate

**Major works**: 3+ years (as of current date)
1. Migration of all team resources to new AWS accounts
   1. Migrate all resources (compute, DB, etc.) to a new AWS account
   2. Migrated under live traffic with no traffic disruptions
   3. Investigated architectures to enable the migration (Kafka/QSink: Duplicate message delivery, Batch: Replicate uploaded files, in both cases temporarily double-processing on both accounts), determined and implemented solutions
2. Design and development of Segments API
   1. Previously, our sole consumer (Context API) directly read from our DB
   2. To remove that dependency, and allow our service to scale, began development of a new Segments API, to allow any service to consume our data via an API call
   3. Led design and development, leading our team and assigning out tickets to develop the service
3. On short notice, add new features and dramatically scale Segmentation to support a new critical use case, Mission Control / Optimizely, which provides feature flags within Capital One
   1. Feature: We only supported 1 ID type, Optimizely supported 5 ID types. With a sudden <2 month due date, designed a solution to support multiple ID types within our existing system and databases, implemented the solution, and released 1 week ahead of the critical due date to support the migration.
   2. PT tested and scaled up Segments API to handle a dramatic increase in TPS (300 -> 5000)
   3. Learned Databricks from scratch and implemented a script to receive, register, reformat, and upload the massive quantity of migration data.
   3. Researched and implemented plan to allow for data migration without user impact. The Optimizely data would take 2-3 days to process within our system. To avoid user impact, found and implemented a low-priority queue on our AWS Batch service, allowing for processing of the migration files during natural downtime.
4. Implemented Batch Segment Loader Parallelization
   1. Proposed and got leadership buy-in on adding parallelization to Batch Segment Loader
   2. Found a simple change, where with little to no development work, parallelization can be enabled on Segment Loader. Investigated and proved that system was already idempotent, added warning notifications for rare cases where conflicts may arise from parallel runs.
   3. Reduced average file processing time from 40m to 10m. Eliminated a worst-case scenario where files take 1hr30m to process (1 file takes 40m to run, and blocks the entire queue)
   4. Resolved a key blocker where our team may not be able to handle the massive traffic increases (3x to 5x increase) from upcoming migrations - the Optimizely migration to Segmentation, and the Discover Financial System merger and migration to Capital One systems
5. Designed and implemented system to achieve 90% cost savings
   1. Using detailed knowledge of our system, proposed a plan to reduce costs by 90% (18k per month, 216k per year) by reducing unnecessary writes to DB
      1. The problem: Our users write batch files to Segment Loader. These have tens of millions of records, and are 90% identical between uploads. But the entire file is written to the DB each time, despite 90% of the writes being redundant.
      2. Solution: Identify which rows are new, which where removed, and which have no changes, between uploads via historical file comparisons. Only write the updated rows to the DB. Implement a new system to track the last full file refresh, and refresh files near {that date + file TTL} to ensure data that is still active but unupdated remains on the DB.
   2. Related developments: ADD and REMOVE records, TTL refresh
6. Update Batch Segment Loader to support ADDs and REMOVEs
   1. Previously, Segment Loader only supported full OVERWRITEs (replace all records, typically with identical records)
   2. To support our new Optimizely users, and achieve feature-parity with the old system, added support for ADDs and REMOVEs to Batch Segmentation
   3. Performed a significant refactor, updating the internals of Batch Segment Loader to use Apache Spark, to ease this migration and all future work
7. Minor
   1. Segment Registry: Require all segments to register, so that we have metadata, validation data, and team contact info for all segments
   2. SFMC Feedback Consumer: Cross-contribute a service to the SFMC team to consume error messages (invalid record, could not process) from our Real Time Segments consumer, and so enable them to know about failed real time uploads
   3. Segment Loader Notifications: To provide our customers with better notifications and visibility into their file history, integrated Batch Segment Loader with Slack and wrote post-processing notifications to Slack
      1. Researched and learned how to create and work with Slack bots from scratch
      2. Filled a major feature gap. Publishers previously could only view their last processing report. Now could view a report for all files in history. Not ideal solution (can't be queried), but developed and released far more quickly then alternatives that would allow for querying report history.
   4. Cross-Contributed Cost Savings: Assisted a neighboring team in understanding AWS cost reporting, showing them extreme logging costs from their service, enabling $15k/month savings
!!! Items past August 2025 not included !!!
1. Future items not yet included
   1. OneStream Migration???

Team Alpha Centauri owns APEX Segmentation. This was previously owned by my previous team, but is becoming ever more important in the C1 ecosystem. As such, a new team was created to own it, and I transferred to that team.

Moved to team Alpha Centauri in a reorg. 

## June 2023 - Transfer to team Alpha Centauri

### February 2022 (after 1.5 years) - Promoted to Senior Software Engineer / Senior Associate

**Major works**: On team 2 years
1. Led effort to PAR certify all 4 of our APIs
   1. PAR certification is a series of testing and standardization requirements, that increase confidence in releases, allowing for more routine releases with less risk of incidents. Unlocks the ability to release during daytime / high customer traffic.
   2. Create automated test suite from scratch for all 4 APIs, covering all feature flows. Up unit test coverage from sometimes <50% to 80%. Move from custom pipelines to C1-managed standard pipelines. Formalize performance testing procedures, metrics to track, and reporting of PT results.
   3. Result: Dramatic drop in release-incidents. Team is granted permission for daytime releases. Far greater team confidence in new features and developments.
2. To support a new use case in C1, led design, development, and release of Real Time Segments
   1. Envoy has long had "batch segments", segments that can be updated once a day (at max once every few hours) with a notable processing delay (10m-1hr). To support a new use case, we developed "real time segments", which supports continuous segment updates with <200ms delays.
   2. Design: Reading from a Kafka consumer, use an SQS as a temporary buffer, process across Lambda instances, and upload to a DB to be read by consumers
   3. Led all parts of development, from research into options, design, implementation (partially shared), testing, and release.
3. Minor developments
   1. Deprecate Cassandra DB and migrate to DynamoDB
   2. PT test and right-size all AWS EC2 instances, achieving cost savings of thousands of dollars per month

Team Envoy sits within the APEX org. APEX handles delivering messages to customers on C1 frontend apps, such as advertising other C1 products and notifications about things such as upcoming payments. Teams before us (DIMO and Metaverse) handles Campaign Creation. A team after us handles Qualification, deciding which of the many competing messages to display. Envoy handles a large variety of tasks to glue those two together. These are: 
1. Context API, which calls 10-20 backend APIs, processes and packages their responses, and sends the "context" to the Qualification engine to make its decision.
2. Get Messages API, a bridge between the C1 customer frontends and the Qualification engine.
3. Get Content API, which once the qualification engine determines which campaign wins, determines what to display for that campaign and returns that info to the C1 customer frontends.
4. Segmentation, an important feature Context API consumes, which allows C1 teams to define custom ID lists, that they can use as allow or deny lists within Campaign Creation.

Rotated to team Envoy as part of TDP (Talent Development Program) 1-year rotation.

## August 2021 - Rotate to team Envoy

June 2021 - team Abra and team Thundercats merge
- C1 Mobile App development teams are supposed to be composed of 5 developers: 2 iOS, 2 Andriod, and a senior dev who swaps betweem them
- Due to COVID chaos, my team had only 3: 1 Android, 1 iOS, 1 senior
- The senior dev left the company around this date, leaving me as the sole iOS developer, and I was scheduled to rotate off in 2 months. As such, we were merged with team Thundercats to provide emergency continuity. I trained the new devs on our tech stack before leaving the team.

**Major works**: On team 1 year
1. Develop the ADO (Account Display Options) plugin
   1. Fresh out of college, find myself as the de-facto sole iOS developer in team Abra (other iOS developer is focused on Android as it has a longer tech backlog). Take ownership of a major migration and upgrade project. Move the ADO feature to a new component structure in the C1 mobile app called "plugins", a small component that can be developed and tested seperately from the app and enabled after development. Upgrade this feature to meet new design standards and add new features. This feature provides the ability to reorder account tiles on the app homepage, give accounts nicknames, change their display color, and other display editing options.
   2. Developed this feature effectively solo and only a few months after college graduation (development was from Feb to Jul 2021)
2. Rebuild the error tile
   1. Migrate the existing error tile to the new plugin format (see above for plugin details)
3. Emergency knowledge transfer
   1. Due to COVID chaos, my team had 3 out of 5 intended developers. It farther decreased to 2/5, and I was rotating out of the team shortly. The team was quickly merged with another team to ensure continuity and maintenance, and I trained up the new team and taught them our tech stack before transferring out shortly after.

Join team Abra. This team is part of the Capital One Mobile app team. The team owns both Android and iOS development, but I work on the iOS side. The team owns Account Tiles on the homepage and the settings page associated with them.

Join Capital One full time out of college. Job level is Software Engineer / Associate. 

## August 2020 - Join Capital One on team Abra

## May 2019 to August 2019

Internship

- Over 10 weeks, working in a team with 6 other interns, migrated a mission-critical database from an AWS EC2 instance so AWS RDS
  - The DB was originally built ona custom EC2 because, in the past, RDS didn't have sufficient uptime / reliability to support this DB
  - DB read response time improved by 160%, and API response time improved by 14%

??? TODO converge internship section to later sections