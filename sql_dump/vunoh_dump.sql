BEGIN TRANSACTION;
CREATE TABLE "accounts_accountinvitation" ("id" char(32) NOT NULL PRIMARY KEY, "email" varchar(254) NOT NULL UNIQUE, "role" varchar(20) NOT NULL, "token" varchar(64) NOT NULL UNIQUE, "status" varchar(20) NOT NULL, "created_at" datetime NOT NULL, "expires_at" datetime NOT NULL, "accepted_at" datetime NULL, "invited_by_id" bigint NULL REFERENCES "accounts_user" ("id") DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE "accounts_user" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "password" varchar(128) NOT NULL, "last_login" datetime NULL, "is_superuser" bool NOT NULL, "email" varchar(254) NOT NULL UNIQUE, "first_name" varchar(150) NOT NULL, "last_name" varchar(150) NOT NULL, "phone_number" varchar(30) NOT NULL, "company_name" varchar(150) NOT NULL, "role" varchar(20) NOT NULL, "is_active" bool NOT NULL, "is_staff" bool NOT NULL, "date_joined" datetime NOT NULL);
INSERT INTO "accounts_user" VALUES(1,'pbkdf2_sha256$1000000$gWPWvbcEF4vf2fav0nDfzs$Z5gDA7ljHbD1V3P1CCM3u6SaCL3qQJX5SpHQbHh/w4c=',NULL,1,'demo@vunoh.com','Demo','User','+254700000000','Vunoh Demo','manager',1,1,'2026-05-12 17:31:03.599977');
INSERT INTO "accounts_user" VALUES(2,'pbkdf2_sha256$1000000$eo5O0Prm2MvE7BQzro4tgc$1b9nw7JliPwfJz0LgbutB1HbWsnB79TnK73yYphVtI8=',NULL,0,'operator@vunoh.com','Demo','Operator','+254711111111','Vunoh Demo','operator',1,0,'2026-05-12 18:08:13.454436');
INSERT INTO "accounts_user" VALUES(3,'pbkdf2_sha256$1000000$oo5j8lqGnPrQqeNsv5Dxdt$akcwH0a+PtzCqBdZaFa1dyT5aBLG9DuRxMYugvVxbIY=',NULL,0,'manager@vunoh.com','Demo','Manager','+254722222222','Vunoh Demo','manager',1,1,'2026-05-12 18:08:14.530589');
INSERT INTO "accounts_user" VALUES(4,'pbkdf2_sha256$1000000$SMkkRn5rY6UFtgwBMOYttS$dse5ZAT0IK1H3qWeKZLN51Gt5bmqdfV5gcxYIzAX87A=',NULL,0,'customer@vunoh.com','Demo','Customer','+254733333333','Vunoh Demo','customer',1,0,'2026-05-12 18:09:17.065552');
CREATE TABLE "accounts_user_groups" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "user_id" bigint NOT NULL REFERENCES "accounts_user" ("id") DEFERRABLE INITIALLY DEFERRED, "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE "accounts_user_user_permissions" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "user_id" bigint NOT NULL REFERENCES "accounts_user" ("id") DEFERRABLE INITIALLY DEFERRED, "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE "auth_group" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "name" varchar(150) NOT NULL UNIQUE);
CREATE TABLE "auth_group_permissions" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED, "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED);
CREATE TABLE "auth_permission" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "content_type_id" integer NOT NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED, "codename" varchar(100) NOT NULL, "name" varchar(255) NOT NULL);
INSERT INTO "auth_permission" VALUES(1,1,'add_logentry','Can add log entry');
INSERT INTO "auth_permission" VALUES(2,1,'change_logentry','Can change log entry');
INSERT INTO "auth_permission" VALUES(3,1,'delete_logentry','Can delete log entry');
INSERT INTO "auth_permission" VALUES(4,1,'view_logentry','Can view log entry');
INSERT INTO "auth_permission" VALUES(5,2,'add_permission','Can add permission');
INSERT INTO "auth_permission" VALUES(6,2,'change_permission','Can change permission');
INSERT INTO "auth_permission" VALUES(7,2,'delete_permission','Can delete permission');
INSERT INTO "auth_permission" VALUES(8,2,'view_permission','Can view permission');
INSERT INTO "auth_permission" VALUES(9,3,'add_group','Can add group');
INSERT INTO "auth_permission" VALUES(10,3,'change_group','Can change group');
INSERT INTO "auth_permission" VALUES(11,3,'delete_group','Can delete group');
INSERT INTO "auth_permission" VALUES(12,3,'view_group','Can view group');
INSERT INTO "auth_permission" VALUES(13,4,'add_contenttype','Can add content type');
INSERT INTO "auth_permission" VALUES(14,4,'change_contenttype','Can change content type');
INSERT INTO "auth_permission" VALUES(15,4,'delete_contenttype','Can delete content type');
INSERT INTO "auth_permission" VALUES(16,4,'view_contenttype','Can view content type');
INSERT INTO "auth_permission" VALUES(17,5,'add_session','Can add session');
INSERT INTO "auth_permission" VALUES(18,5,'change_session','Can change session');
INSERT INTO "auth_permission" VALUES(19,5,'delete_session','Can delete session');
INSERT INTO "auth_permission" VALUES(20,5,'view_session','Can view session');
INSERT INTO "auth_permission" VALUES(21,6,'add_user','Can add user');
INSERT INTO "auth_permission" VALUES(22,6,'change_user','Can change user');
INSERT INTO "auth_permission" VALUES(23,6,'delete_user','Can delete user');
INSERT INTO "auth_permission" VALUES(24,6,'view_user','Can view user');
INSERT INTO "auth_permission" VALUES(25,7,'add_task','Can add task');
INSERT INTO "auth_permission" VALUES(26,7,'change_task','Can change task');
INSERT INTO "auth_permission" VALUES(27,7,'delete_task','Can delete task');
INSERT INTO "auth_permission" VALUES(28,7,'view_task','Can view task');
INSERT INTO "auth_permission" VALUES(29,8,'add_taskentity','Can add task entity');
INSERT INTO "auth_permission" VALUES(30,8,'change_taskentity','Can change task entity');
INSERT INTO "auth_permission" VALUES(31,8,'delete_taskentity','Can delete task entity');
INSERT INTO "auth_permission" VALUES(32,8,'view_taskentity','Can view task entity');
INSERT INTO "auth_permission" VALUES(33,9,'add_taskmessage','Can add task message');
INSERT INTO "auth_permission" VALUES(34,9,'change_taskmessage','Can change task message');
INSERT INTO "auth_permission" VALUES(35,9,'delete_taskmessage','Can delete task message');
INSERT INTO "auth_permission" VALUES(36,9,'view_taskmessage','Can view task message');
INSERT INTO "auth_permission" VALUES(37,10,'add_taskriskfactor','Can add task risk factor');
INSERT INTO "auth_permission" VALUES(38,10,'change_taskriskfactor','Can change task risk factor');
INSERT INTO "auth_permission" VALUES(39,10,'delete_taskriskfactor','Can delete task risk factor');
INSERT INTO "auth_permission" VALUES(40,10,'view_taskriskfactor','Can view task risk factor');
INSERT INTO "auth_permission" VALUES(41,11,'add_taskstatushistory','Can add task status history');
INSERT INTO "auth_permission" VALUES(42,11,'change_taskstatushistory','Can change task status history');
INSERT INTO "auth_permission" VALUES(43,11,'delete_taskstatushistory','Can delete task status history');
INSERT INTO "auth_permission" VALUES(44,11,'view_taskstatushistory','Can view task status history');
INSERT INTO "auth_permission" VALUES(45,12,'add_taskstep','Can add task step');
INSERT INTO "auth_permission" VALUES(46,12,'change_taskstep','Can change task step');
INSERT INTO "auth_permission" VALUES(47,12,'delete_taskstep','Can delete task step');
INSERT INTO "auth_permission" VALUES(48,12,'view_taskstep','Can view task step');
INSERT INTO "auth_permission" VALUES(49,13,'add_tasktimeline','Can add task timeline');
INSERT INTO "auth_permission" VALUES(50,13,'change_tasktimeline','Can change task timeline');
INSERT INTO "auth_permission" VALUES(51,13,'delete_tasktimeline','Can delete task timeline');
INSERT INTO "auth_permission" VALUES(52,13,'view_tasktimeline','Can view task timeline');
INSERT INTO "auth_permission" VALUES(53,14,'add_accountinvitation','Can add account invitation');
INSERT INTO "auth_permission" VALUES(54,14,'change_accountinvitation','Can change account invitation');
INSERT INTO "auth_permission" VALUES(55,14,'delete_accountinvitation','Can delete account invitation');
INSERT INTO "auth_permission" VALUES(56,14,'view_accountinvitation','Can view account invitation');
CREATE TABLE "django_admin_log" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "object_id" text NULL, "object_repr" varchar(200) NOT NULL, "action_flag" smallint unsigned NOT NULL CHECK ("action_flag" >= 0), "change_message" text NOT NULL, "content_type_id" integer NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED, "user_id" bigint NOT NULL REFERENCES "accounts_user" ("id") DEFERRABLE INITIALLY DEFERRED, "action_time" datetime NOT NULL);
CREATE TABLE "django_content_type" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "app_label" varchar(100) NOT NULL, "model" varchar(100) NOT NULL);
INSERT INTO "django_content_type" VALUES(1,'admin','logentry');
INSERT INTO "django_content_type" VALUES(2,'auth','permission');
INSERT INTO "django_content_type" VALUES(3,'auth','group');
INSERT INTO "django_content_type" VALUES(4,'contenttypes','contenttype');
INSERT INTO "django_content_type" VALUES(5,'sessions','session');
INSERT INTO "django_content_type" VALUES(6,'accounts','user');
INSERT INTO "django_content_type" VALUES(7,'tasks','task');
INSERT INTO "django_content_type" VALUES(8,'tasks','taskentity');
INSERT INTO "django_content_type" VALUES(9,'tasks','taskmessage');
INSERT INTO "django_content_type" VALUES(10,'tasks','taskriskfactor');
INSERT INTO "django_content_type" VALUES(11,'tasks','taskstatushistory');
INSERT INTO "django_content_type" VALUES(12,'tasks','taskstep');
INSERT INTO "django_content_type" VALUES(13,'tasks','tasktimeline');
INSERT INTO "django_content_type" VALUES(14,'accounts','accountinvitation');
CREATE TABLE "django_migrations" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "app" varchar(255) NOT NULL, "name" varchar(255) NOT NULL, "applied" datetime NOT NULL);
INSERT INTO "django_migrations" VALUES(1,'contenttypes','0001_initial','2026-05-12 17:30:24.661010');
INSERT INTO "django_migrations" VALUES(2,'contenttypes','0002_remove_content_type_name','2026-05-12 17:30:24.690726');
INSERT INTO "django_migrations" VALUES(3,'auth','0001_initial','2026-05-12 17:30:24.748396');
INSERT INTO "django_migrations" VALUES(4,'auth','0002_alter_permission_name_max_length','2026-05-12 17:30:24.780612');
INSERT INTO "django_migrations" VALUES(5,'auth','0003_alter_user_email_max_length','2026-05-12 17:30:24.806193');
INSERT INTO "django_migrations" VALUES(6,'auth','0004_alter_user_username_opts','2026-05-12 17:30:24.831946');
INSERT INTO "django_migrations" VALUES(7,'auth','0005_alter_user_last_login_null','2026-05-12 17:30:24.860593');
INSERT INTO "django_migrations" VALUES(8,'auth','0006_require_contenttypes_0002','2026-05-12 17:30:24.880652');
INSERT INTO "django_migrations" VALUES(9,'auth','0007_alter_validators_add_error_messages','2026-05-12 17:30:24.908596');
INSERT INTO "django_migrations" VALUES(10,'auth','0008_alter_user_username_max_length','2026-05-12 17:30:24.937385');
INSERT INTO "django_migrations" VALUES(11,'auth','0009_alter_user_last_name_max_length','2026-05-12 17:30:24.971042');
INSERT INTO "django_migrations" VALUES(12,'auth','0010_alter_group_name_max_length','2026-05-12 17:30:25.011563');
INSERT INTO "django_migrations" VALUES(13,'auth','0011_update_proxy_permissions','2026-05-12 17:30:25.039763');
INSERT INTO "django_migrations" VALUES(14,'auth','0012_alter_user_first_name_max_length','2026-05-12 17:30:25.066194');
INSERT INTO "django_migrations" VALUES(15,'accounts','0001_initial','2026-05-12 17:30:25.120608');
INSERT INTO "django_migrations" VALUES(16,'admin','0001_initial','2026-05-12 17:30:25.182898');
INSERT INTO "django_migrations" VALUES(17,'admin','0002_logentry_remove_auto_add','2026-05-12 17:30:25.222840');
INSERT INTO "django_migrations" VALUES(18,'admin','0003_logentry_add_action_flag_choices','2026-05-12 17:30:25.249017');
INSERT INTO "django_migrations" VALUES(19,'sessions','0001_initial','2026-05-12 17:30:25.288396');
INSERT INTO "django_migrations" VALUES(20,'tasks','0001_initial','2026-05-12 17:30:25.377722');
INSERT INTO "django_migrations" VALUES(21,'tasks','0002_task_created_by','2026-05-12 18:08:07.140758');
INSERT INTO "django_migrations" VALUES(22,'accounts','0002_accountinvitation','2026-05-12 18:14:40.547420');
CREATE TABLE "django_session" ("session_key" varchar(40) NOT NULL PRIMARY KEY, "session_data" text NOT NULL, "expire_date" datetime NOT NULL);
CREATE TABLE "tasks_task" ("id" char(32) NOT NULL PRIMARY KEY, "task_code" varchar(20) NOT NULL UNIQUE, "raw_request" text NOT NULL, "intent" varchar(50) NOT NULL, "risk_score" smallint unsigned NOT NULL CHECK ("risk_score" >= 0), "risk_level" varchar(10) NOT NULL, "ai_confidence" real NOT NULL, "customer_trust_level" varchar(20) NOT NULL, "assigned_team" varchar(100) NOT NULL, "status" varchar(20) NOT NULL, "flagged_reason" text NOT NULL, "ai_payload" text NOT NULL CHECK ((JSON_VALID("ai_payload") OR "ai_payload" IS NULL)), "created_at" datetime NOT NULL, "updated_at" datetime NOT NULL, "created_by_id" bigint NULL REFERENCES "accounts_user" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "tasks_task" VALUES('6fcc50f5ee85432ba524424d8bd38c1a','VUN-2026-0001','Please send KES 20,000 to my mother in Eldoret urgently.','send_money',35,'MEDIUM',92.0,'NEW','Finance Team','Pending','Urgent request detected; Moderate transfer amount','{"intent": "send_money", "confidence": 92.0, "entities": {"amount": "20000", "location": "Eldoret", "recipient": "mother", "urgency": "high"}, "workflow_steps": ["Verify sender identity", "Confirm recipient details", "Review amount and destination", "Initiate transfer", "Send customer confirmation"]}','2026-05-12 18:16:15.116746','2026-05-12 18:16:15.116746',4);
INSERT INTO "tasks_task" VALUES('91856098ff1b4ff191228e5208113e89','VUN-2026-0002','Please verify my land title deed for the plot in Karen.','verify_document',10,'LOW',92.0,'TRUSTED','Legal Team','Pending','Land title verification requires extra scrutiny; Returning customer discount applied','{"intent": "verify_document", "confidence": 92.0, "entities": {"location": "Karen", "document_type": "land_title"}, "workflow_steps": ["Check document type and image quality", "Validate key details against trusted sources", "Escalate to legal review if needed", "Record verification outcome", "Notify customer with summary"]}','2026-05-12 18:16:15.147242','2026-05-12 18:16:15.147242',4);
INSERT INTO "tasks_task" VALUES('fcbdf36a5138444ebee322f2d9e0ac88','VUN-2026-0003','Can someone clean my apartment in Westlands on Friday?','hire_service',10,'LOW',92.0,'NEW','Operations Team','Pending','Service type not specified','{"intent": "hire_service", "confidence": 92.0, "entities": {"location": "Westlands"}, "workflow_steps": ["Confirm service category", "Match local provider", "Schedule task", "Track completion", "Send final confirmation"]}','2026-05-12 18:16:15.170254','2026-05-12 18:16:15.170254',NULL);
INSERT INTO "tasks_task" VALUES('7dfcf71bd12b44c2b9db6288d9bcd300','VUN-2026-0004','I need an airport transfer from JKIA to Runda tomorrow morning.','get_airport_transfer',0,'LOW',92.0,'NEW','Logistics Team','Pending','Routine request with no elevated risk signals','{"intent": "get_airport_transfer", "confidence": 92.0, "entities": {"location": "Airport", "urgency": "medium", "service_type": "airport_transfer"}, "workflow_steps": ["Confirm pickup and drop-off details", "Match a suitable driver", "Schedule transfer window", "Track fulfillment", "Send completion confirmation"]}','2026-05-12 18:16:15.197373','2026-05-12 18:16:15.197373',NULL);
INSERT INTO "tasks_task" VALUES('db9145800139422a984666fcd00167dd','VUN-2026-0005','Can you check the status of task VUN-2026-0001?','check_status',0,'LOW',92.0,'TRUSTED','Customer Support Team','Pending','Returning customer discount applied','{"intent": "check_status", "confidence": 92.0, "entities": {"amount": "2026"}, "workflow_steps": ["Fetch task record", "Review current progress", "Display latest updates to customer"]}','2026-05-12 18:16:15.219641','2026-05-12 18:16:15.219641',NULL);
CREATE TABLE "tasks_taskentity" ("id" char(32) NOT NULL PRIMARY KEY, "entity_key" varchar(50) NOT NULL, "entity_value" text NOT NULL, "task_id" char(32) NOT NULL REFERENCES "tasks_task" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "tasks_taskentity" VALUES('761da5e1c00a4d538b91bbaddb59959c','amount','20000','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskentity" VALUES('d255ea33f097438cb8d596ed8bb23ac9','location','Eldoret','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskentity" VALUES('7effa06a93b349c086963b5af0752e9a','recipient','mother','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskentity" VALUES('07e8607bcae3427788d75886790b9f37','urgency','high','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskentity" VALUES('c6ff326a7ea2495283a153720f03ba8f','location','Karen','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskentity" VALUES('c7277dda3a3e44369709e86dbfc30bf0','document_type','land_title','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskentity" VALUES('b8b0fea087b64caaa378ec237a0649b9','location','Westlands','fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskentity" VALUES('786c9452ea3b452c8711a63df81749f0','location','Airport','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskentity" VALUES('669a4cdc513e4250b00ba6b12ff21865','urgency','medium','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskentity" VALUES('cf349001fe354ec9ae6dab5b8f2fa7b4','service_type','airport_transfer','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskentity" VALUES('2e888cafe77e41c28ceb6fa1557547a2','amount','2026','db9145800139422a984666fcd00167dd');
CREATE TABLE "tasks_taskmessage" ("id" char(32) NOT NULL PRIMARY KEY, "message_type" varchar(20) NOT NULL, "message_content" text NOT NULL, "task_id" char(32) NOT NULL REFERENCES "tasks_task" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "tasks_taskmessage" VALUES('62f77117b43c467fbd7ba282c5068642','whatsapp','Hi! Your request has been received.
Task Code: VUN-2026-0001
Intent: Send Money
We’re processing it now.','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskmessage" VALUES('0b2e531fb094431eb4e5ac1ddec1162b','email','Subject: Request received - VUN-2026-0001

Hello,

We have received your request and created task VUN-2026-0001.
Intent: Send Money
Request summary: Please send KES 20,000 to my mother in Eldoret urgently.

Our team will review the task and update you shortly.
','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskmessage" VALUES('d57f971a489641919dcfd42470e8c04f','sms','VUN-2026-0001: Send Money received. We are processing your request.','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskmessage" VALUES('fc05ab722b7f48c4aacabc28830a0be8','whatsapp','Hi! Your request has been received.
Task Code: VUN-2026-0002
Intent: Verify Document
We’re processing it now.','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskmessage" VALUES('bc03ee34a302404298199b8897b186ae','email','Subject: Request received - VUN-2026-0002

Hello,

We have received your request and created task VUN-2026-0002.
Intent: Verify Document
Request summary: Please verify my land title deed for the plot in Karen.

Our team will review the task and update you shortly.
','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskmessage" VALUES('71b135c65b934d4cb1d7eda47ee38a17','sms','VUN-2026-0002: Verify Document received. We are processing your request.','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskmessage" VALUES('ea37e2e5a25e401f9f31f2d3f29d6e37','whatsapp','Hi! Your request has been received.
Task Code: VUN-2026-0003
Intent: Hire Service
We’re processing it now.','fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskmessage" VALUES('16a81f95bb304553a05595b31550504e','email','Subject: Request received - VUN-2026-0003

Hello,

We have received your request and created task VUN-2026-0003.
Intent: Hire Service
Request summary: Can someone clean my apartment in Westlands on Friday?

Our team will review the task and update you shortly.
','fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskmessage" VALUES('c382fddbd21a434f9becc60abd9b7895','sms','VUN-2026-0003: Hire Service received. We are processing your request.','fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskmessage" VALUES('1540688346d845fab533edaf00924aad','whatsapp','Hi! Your request has been received.
Task Code: VUN-2026-0004
Intent: Get Airport Transfer
We’re processing it now.','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskmessage" VALUES('583758bac2b641bfae9d2d9e2523a3bb','email','Subject: Request received - VUN-2026-0004

Hello,

We have received your request and created task VUN-2026-0004.
Intent: Get Airport Transfer
Request summary: I need an airport transfer from JKIA to Runda tomorrow morning.

Our team will review the task and update you shortly.
','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskmessage" VALUES('60d26d4d966d4abf8a1c5a1af3b345c1','sms','VUN-2026-0004: Get Airport Transfer received. We are processing your request.','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskmessage" VALUES('a335d0e95e1b4400b99fd7654800d6ef','whatsapp','Hi! Your request has been received.
Task Code: VUN-2026-0005
Intent: Check Status
We’re processing it now.','db9145800139422a984666fcd00167dd');
INSERT INTO "tasks_taskmessage" VALUES('5285169b918b4feca74a091b31a88dcc','email','Subject: Request received - VUN-2026-0005

Hello,

We have received your request and created task VUN-2026-0005.
Intent: Check Status
Request summary: Can you check the status of task VUN-2026-0001?

Our team will review the task and update you shortly.
','db9145800139422a984666fcd00167dd');
INSERT INTO "tasks_taskmessage" VALUES('a74fd10aede949f68871992cd78e4bdd','sms','VUN-2026-0005: Check Status received. We are processing your request.','db9145800139422a984666fcd00167dd');
CREATE TABLE "tasks_taskriskfactor" ("id" char(32) NOT NULL PRIMARY KEY, "factor_name" varchar(100) NOT NULL, "factor_score" integer NOT NULL, "explanation" text NOT NULL, "task_id" char(32) NOT NULL REFERENCES "tasks_task" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "tasks_taskriskfactor" VALUES('6b55ecebe3114154b278485f60478a49','Urgency',20,'Urgent request detected','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskriskfactor" VALUES('38d2f6d9330b4956892f43e5e4e8c751','Amount',15,'Moderate transfer amount','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskriskfactor" VALUES('5f606ec828ae4db2819a82396ba31787','Document type',25,'Land title verification requires extra scrutiny','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskriskfactor" VALUES('be4c1c2bfac64aa087618294840e1130','Customer history',-15,'Returning customer discount applied','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskriskfactor" VALUES('70e755c54c6b48149394c10f5e9261f8','Service clarity',10,'Service type not specified','fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskriskfactor" VALUES('7f9eb52e76ee4f018803586b42470f5f','Baseline assessment',0,'No elevated risk signals detected','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskriskfactor" VALUES('e73dfd319b264efc91d48b04c88f9ddf','Customer history',-15,'Returning customer discount applied','db9145800139422a984666fcd00167dd');
CREATE TABLE "tasks_taskstatushistory" ("id" char(32) NOT NULL PRIMARY KEY, "old_status" varchar(20) NOT NULL, "new_status" varchar(20) NOT NULL, "note" text NOT NULL, "changed_at" datetime NOT NULL, "task_id" char(32) NOT NULL REFERENCES "tasks_task" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "tasks_taskstatushistory" VALUES('9877bd1f55244867b2e2db135c616539','','Pending','Task created','2026-05-12 18:16:15.129444','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskstatushistory" VALUES('d07ed8fd5f174fe5afc4e4a4352ad96e','','Pending','Task created','2026-05-12 18:16:15.156300','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskstatushistory" VALUES('614bb8507deb49c3a5fb0427de9159a4','','Pending','Task created','2026-05-12 18:16:15.176866','fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskstatushistory" VALUES('e1e52072d596462d8e7ff1f17b143efa','','Pending','Task created','2026-05-12 18:16:15.205991','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskstatushistory" VALUES('2b51691f263e40cba432e992e85bfbf9','','Pending','Task created','2026-05-12 18:16:15.227770','db9145800139422a984666fcd00167dd');
CREATE TABLE "tasks_taskstep" ("id" char(32) NOT NULL PRIMARY KEY, "step_order" smallint unsigned NOT NULL CHECK ("step_order" >= 0), "step_description" text NOT NULL, "completed" bool NOT NULL, "task_id" char(32) NOT NULL REFERENCES "tasks_task" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "tasks_taskstep" VALUES('0b1333ef9fa84e4c817a39c9d30d991e',1,'Verify sender identity',0,'6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskstep" VALUES('2c7208c0c3694fc4afa6cbab2a49bde1',2,'Confirm recipient details',0,'6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskstep" VALUES('6611b5d887dc42129b6f9798cfba465a',3,'Review amount and destination',0,'6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskstep" VALUES('e9d4c399710740409f877158c1519b56',4,'Initiate transfer',0,'6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskstep" VALUES('d82828faa9eb46dd994a09344774c3a2',5,'Send customer confirmation',0,'6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_taskstep" VALUES('691c0efdcc104477ab8d19c3e2548b33',1,'Check document type and image quality',0,'91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskstep" VALUES('5ad40ac15f8b476a896aeac7ac4fe56c',2,'Validate key details against trusted sources',0,'91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskstep" VALUES('06f018d3ee4c4f10a8265d9a6c76b853',3,'Escalate to legal review if needed',0,'91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskstep" VALUES('8737f7cbeac645f1b44381ccd3055dc0',4,'Record verification outcome',0,'91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskstep" VALUES('bb89d8a4e97642fb90cca1edc5f0a41a',5,'Notify customer with summary',0,'91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_taskstep" VALUES('746c3b046dde4a72b0ff68fdcaf2114c',1,'Confirm service category',0,'fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskstep" VALUES('d5b79483c5ce4a8c9700d3ecd47db941',2,'Match local provider',0,'fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskstep" VALUES('84b038ead0b34ab2a529a47d99d5745b',3,'Schedule task',0,'fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskstep" VALUES('14257359356a49ef927bc193bdf602b4',4,'Track completion',0,'fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskstep" VALUES('1e56a2424f2d4ef396491eb68ddc5c2a',5,'Send final confirmation',0,'fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_taskstep" VALUES('49c95352862749b994df0260f5b73c51',1,'Confirm pickup and drop-off details',0,'7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskstep" VALUES('d9f8feabf1474e15bb911185f280e1f1',2,'Match a suitable driver',0,'7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskstep" VALUES('8a6c26a89fe64354a52ef31d2a3c061c',3,'Schedule transfer window',0,'7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskstep" VALUES('7428b22766ea4ed2bd228d3d1dfc0199',4,'Track fulfillment',0,'7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskstep" VALUES('7e6ff1572cd24dd99c05d131b481efcd',5,'Send completion confirmation',0,'7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_taskstep" VALUES('5176fc023b1a4f56a23e96c413631931',1,'Fetch task record',0,'db9145800139422a984666fcd00167dd');
INSERT INTO "tasks_taskstep" VALUES('9bc5aab70d454879ae75f2231665067f',2,'Review current progress',0,'db9145800139422a984666fcd00167dd');
INSERT INTO "tasks_taskstep" VALUES('57e79df7ca91494fbe35111c14b9296d',3,'Display latest updates to customer',0,'db9145800139422a984666fcd00167dd');
CREATE TABLE "tasks_tasktimeline" ("id" char(32) NOT NULL PRIMARY KEY, "event" text NOT NULL, "detail" text NOT NULL, "timestamp" datetime NOT NULL, "task_id" char(32) NOT NULL REFERENCES "tasks_task" ("id") DEFERRABLE INITIALLY DEFERRED);
INSERT INTO "tasks_tasktimeline" VALUES('325e509b08704d5e9d063968f33b4fe8','Task created and queued for review','Assigned to Finance Team','2026-05-12 18:16:15.130813','6fcc50f5ee85432ba524424d8bd38c1a');
INSERT INTO "tasks_tasktimeline" VALUES('bb844e531a1246788a6ddff8fc16519d','Task created and queued for review','Assigned to Legal Team','2026-05-12 18:16:15.156300','91856098ff1b4ff191228e5208113e89');
INSERT INTO "tasks_tasktimeline" VALUES('e966a675456d4908af3b0830d50ccc36','Task created and queued for review','Assigned to Operations Team','2026-05-12 18:16:15.177880','fcbdf36a5138444ebee322f2d9e0ac88');
INSERT INTO "tasks_tasktimeline" VALUES('8f6b8d36cd494f438dabd2fae504692c','Task created and queued for review','Assigned to Logistics Team','2026-05-12 18:16:15.206496','7dfcf71bd12b44c2b9db6288d9bcd300');
INSERT INTO "tasks_tasktimeline" VALUES('97848c41a56d4ae8ac7fe780e2f36022','Task created and queued for review','Assigned to Customer Support Team','2026-05-12 18:16:15.227770','db9145800139422a984666fcd00167dd');
CREATE UNIQUE INDEX "django_content_type_app_label_model_76bd3d3b_uniq" ON "django_content_type" ("app_label", "model");
CREATE UNIQUE INDEX "auth_group_permissions_group_id_permission_id_0cd325b0_uniq" ON "auth_group_permissions" ("group_id", "permission_id");
CREATE INDEX "auth_group_permissions_group_id_b120cbf9" ON "auth_group_permissions" ("group_id");
CREATE INDEX "auth_group_permissions_permission_id_84c5c92e" ON "auth_group_permissions" ("permission_id");
CREATE UNIQUE INDEX "auth_permission_content_type_id_codename_01ab375a_uniq" ON "auth_permission" ("content_type_id", "codename");
CREATE INDEX "auth_permission_content_type_id_2f476e4b" ON "auth_permission" ("content_type_id");
CREATE UNIQUE INDEX "accounts_user_groups_user_id_group_id_59c0b32f_uniq" ON "accounts_user_groups" ("user_id", "group_id");
CREATE INDEX "accounts_user_groups_user_id_52b62117" ON "accounts_user_groups" ("user_id");
CREATE INDEX "accounts_user_groups_group_id_bd11a704" ON "accounts_user_groups" ("group_id");
CREATE UNIQUE INDEX "accounts_user_user_permissions_user_id_permission_id_2ab516c2_uniq" ON "accounts_user_user_permissions" ("user_id", "permission_id");
CREATE INDEX "accounts_user_user_permissions_user_id_e4f0a161" ON "accounts_user_user_permissions" ("user_id");
CREATE INDEX "accounts_user_user_permissions_permission_id_113bb443" ON "accounts_user_user_permissions" ("permission_id");
CREATE INDEX "django_admin_log_content_type_id_c4bce8eb" ON "django_admin_log" ("content_type_id");
CREATE INDEX "django_admin_log_user_id_c564eba6" ON "django_admin_log" ("user_id");
CREATE INDEX "django_session_expire_date_a5c62663" ON "django_session" ("expire_date");
CREATE INDEX "tasks_taskentity_task_id_8ca60fcb" ON "tasks_taskentity" ("task_id");
CREATE INDEX "tasks_taskmessage_task_id_93ac4d40" ON "tasks_taskmessage" ("task_id");
CREATE INDEX "tasks_taskriskfactor_task_id_817ebf61" ON "tasks_taskriskfactor" ("task_id");
CREATE INDEX "tasks_taskstatushistory_task_id_46dce724" ON "tasks_taskstatushistory" ("task_id");
CREATE INDEX "tasks_taskstep_task_id_0369112b" ON "tasks_taskstep" ("task_id");
CREATE INDEX "tasks_tasktimeline_task_id_9292bf0d" ON "tasks_tasktimeline" ("task_id");
CREATE INDEX "tasks_task_created_by_id_1345568a" ON "tasks_task" ("created_by_id");
CREATE INDEX "accounts_accountinvitation_invited_by_id_714f21ae" ON "accounts_accountinvitation" ("invited_by_id");
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('django_migrations',22);
INSERT INTO "sqlite_sequence" VALUES('django_content_type',14);
INSERT INTO "sqlite_sequence" VALUES('auth_permission',56);
INSERT INTO "sqlite_sequence" VALUES('auth_group',0);
INSERT INTO "sqlite_sequence" VALUES('django_admin_log',0);
INSERT INTO "sqlite_sequence" VALUES('accounts_user',4);
COMMIT;
