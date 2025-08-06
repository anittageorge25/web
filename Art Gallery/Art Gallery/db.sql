/*
SQLyog Community v13.1.6 (64 bit)
MySQL - 10.4.24-MariaDB : Database - art_gallery
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`art_gallery` /*!40100 DEFAULT CHARACTER SET utf8mb4 */;

USE `art_gallery`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=77 DEFAULT CHARSET=utf8mb4;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add artworks',6,'add_artworks'),
(22,'Can change artworks',6,'change_artworks'),
(23,'Can delete artworks',6,'delete_artworks'),
(24,'Can view artworks',6,'view_artworks'),
(25,'Can add payment',7,'add_payment'),
(26,'Can change payment',7,'change_payment'),
(27,'Can delete payment',7,'delete_payment'),
(28,'Can view payment',7,'view_payment'),
(29,'Can add profile',8,'add_profile'),
(30,'Can change profile',8,'change_profile'),
(31,'Can delete profile',8,'delete_profile'),
(32,'Can view profile',8,'view_profile'),
(33,'Can add review',9,'add_review'),
(34,'Can change review',9,'change_review'),
(35,'Can delete review',9,'delete_review'),
(36,'Can view review',9,'view_review'),
(37,'Can add category',10,'add_category'),
(38,'Can change category',10,'change_category'),
(39,'Can delete category',10,'delete_category'),
(40,'Can view category',10,'view_category'),
(41,'Can add size_det',11,'add_size_det'),
(42,'Can change size_det',11,'change_size_det'),
(43,'Can delete size_det',11,'delete_size_det'),
(44,'Can view size_det',11,'view_size_det'),
(45,'Can add wishlist',12,'add_wishlist'),
(46,'Can change wishlist',12,'change_wishlist'),
(47,'Can delete wishlist',12,'delete_wishlist'),
(48,'Can view wishlist',12,'view_wishlist'),
(49,'Can add arts',13,'add_arts'),
(50,'Can change arts',13,'change_arts'),
(51,'Can delete arts',13,'delete_arts'),
(52,'Can view arts',13,'view_arts'),
(53,'Can add login',14,'add_login'),
(54,'Can change login',14,'change_login'),
(55,'Can delete login',14,'delete_login'),
(56,'Can view login',14,'view_login'),
(57,'Can add user',15,'add_user'),
(58,'Can change user',15,'change_user'),
(59,'Can delete user',15,'delete_user'),
(60,'Can view user',15,'view_user'),
(61,'Can add request_det',16,'add_request_det'),
(62,'Can change request_det',16,'change_request_det'),
(63,'Can delete request_det',16,'delete_request_det'),
(64,'Can view request_det',16,'view_request_det'),
(65,'Can add complaint',17,'add_complaint'),
(66,'Can change complaint',17,'change_complaint'),
(67,'Can delete complaint',17,'delete_complaint'),
(68,'Can view complaint',17,'view_complaint'),
(69,'Can add booking',18,'add_booking'),
(70,'Can change booking',18,'change_booking'),
(71,'Can delete booking',18,'delete_booking'),
(72,'Can view booking',18,'view_booking'),
(73,'Can add session',19,'add_session'),
(74,'Can change session',19,'change_session'),
(75,'Can delete session',19,'delete_session'),
(76,'Can view session',19,'view_session');

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `auth_user` */

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) unsigned NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(13,'main','arts'),
(6,'main','artworks'),
(18,'main','booking'),
(10,'main','category'),
(17,'main','complaint'),
(14,'main','login'),
(7,'main','payment'),
(8,'main','profile'),
(16,'main','request_det'),
(9,'main','review'),
(11,'main','size_det'),
(15,'main','user'),
(12,'main','wishlist'),
(19,'sessions','session');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'contenttypes','0001_initial','2023-03-15 18:56:12.895375'),
(2,'auth','0001_initial','2023-03-15 18:56:13.303909'),
(3,'admin','0001_initial','2023-03-15 18:56:13.473494'),
(4,'admin','0002_logentry_remove_auto_add','2023-03-15 18:56:13.486529'),
(5,'admin','0003_logentry_add_action_flag_choices','2023-03-15 18:56:13.506582'),
(6,'contenttypes','0002_remove_content_type_name','2023-03-15 18:56:13.571208'),
(7,'auth','0002_alter_permission_name_max_length','2023-03-15 18:56:13.627248'),
(8,'auth','0003_alter_user_email_max_length','2023-03-15 18:56:13.651793'),
(9,'auth','0004_alter_user_username_opts','2023-03-15 18:56:13.666833'),
(10,'auth','0005_alter_user_last_login_null','2023-03-15 18:56:13.708790'),
(11,'auth','0006_require_contenttypes_0002','2023-03-15 18:56:13.712201'),
(12,'auth','0007_alter_validators_add_error_messages','2023-03-15 18:56:13.729251'),
(13,'auth','0008_alter_user_username_max_length','2023-03-15 18:56:13.752978'),
(14,'auth','0009_alter_user_last_name_max_length','2023-03-15 18:56:13.774031'),
(15,'auth','0010_alter_group_name_max_length','2023-03-15 18:56:13.797090'),
(16,'auth','0011_update_proxy_permissions','2023-03-15 18:56:13.817144'),
(17,'auth','0012_alter_user_first_name_max_length','2023-03-15 18:56:13.839209'),
(18,'main','0001_initial','2023-03-15 18:58:08.333709'),
(19,'sessions','0001_initial','2023-03-15 18:59:01.697629');

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values 
('aokp9ora10x7i4s60uq1w7phv3r9i3yl','.eJw1yrEOgjAUheF3uTMDtCrKRkAcjAEGE3VpKBSsrW2BQoLGdxdMnM73J-cNpOy72mrBFARgrptLis91Gx7Gh4lwnMcok3SdID9LB_cVPu-8HHHR3o5i3KqTm-kKr5JORTnD1t2DA1I3XBFeQYAcGHrW_ew5QMVfy4A3f622hVy88-cyxWQnw-amWguuGmIn-HwBo9czWw:1pcWhk:XgLqw2Y7BCkhFt5D5syK6u4kBjDTQz3Ol4YF0Q-Wo1M','2023-03-29 19:22:32.852390');

/*Table structure for table `main_arts` */

DROP TABLE IF EXISTS `main_arts`;

CREATE TABLE `main_arts` (
  `arts_id` int(11) NOT NULL AUTO_INCREMENT,
  `arts_name` varchar(225) NOT NULL,
  `image` varchar(100) NOT NULL,
  `amount` varchar(225) NOT NULL,
  `a_description` varchar(1000) NOT NULL,
  `category_id` int(11) NOT NULL,
  `size_det_id` int(11) NOT NULL,
  PRIMARY KEY (`arts_id`),
  KEY `main_arts_category_id_d83570a0_fk_main_category_category_id` (`category_id`),
  KEY `main_arts_size_det_id_cc4086fb_fk_main_size_det_size_det_id` (`size_det_id`),
  CONSTRAINT `main_arts_category_id_d83570a0_fk_main_category_category_id` FOREIGN KEY (`category_id`) REFERENCES `main_category` (`category_id`),
  CONSTRAINT `main_arts_size_det_id_cc4086fb_fk_main_size_det_size_det_id` FOREIGN KEY (`size_det_id`) REFERENCES `main_size_det` (`size_det_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_arts` */

insert  into `main_arts`(`arts_id`,`arts_name`,`image`,`amount`,`a_description`,`category_id`,`size_det_id`) values 
(1,' aaq ','img_bg_1.jpg','150','sample data',1,1);

/*Table structure for table `main_artworks` */

DROP TABLE IF EXISTS `main_artworks`;

CREATE TABLE `main_artworks` (
  `artworks_id` int(11) NOT NULL AUTO_INCREMENT,
  `uploadimage` varchar(100) NOT NULL,
  PRIMARY KEY (`artworks_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_artworks` */

/*Table structure for table `main_booking` */

DROP TABLE IF EXISTS `main_booking`;

CREATE TABLE `main_booking` (
  `booking_id` int(11) NOT NULL AUTO_INCREMENT,
  `amount` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  `status` varchar(225) NOT NULL,
  `arts_id` int(11) NOT NULL,
  `size_det_id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`booking_id`),
  KEY `main_booking_arts_id_a92502da_fk_main_arts_arts_id` (`arts_id`),
  KEY `main_booking_size_det_id_4b424186_fk_main_size_det_size_det_id` (`size_det_id`),
  KEY `main_booking_user_id_7fb45758_fk_main_user_user_id` (`user_id`),
  CONSTRAINT `main_booking_arts_id_a92502da_fk_main_arts_arts_id` FOREIGN KEY (`arts_id`) REFERENCES `main_arts` (`arts_id`),
  CONSTRAINT `main_booking_size_det_id_4b424186_fk_main_size_det_size_det_id` FOREIGN KEY (`size_det_id`) REFERENCES `main_size_det` (`size_det_id`),
  CONSTRAINT `main_booking_user_id_7fb45758_fk_main_user_user_id` FOREIGN KEY (`user_id`) REFERENCES `main_user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_booking` */

insert  into `main_booking`(`booking_id`,`amount`,`date`,`status`,`arts_id`,`size_det_id`,`user_id`) values 
(1,'197','2023-03-16','Paid',1,1,1);

/*Table structure for table `main_category` */

DROP TABLE IF EXISTS `main_category`;

CREATE TABLE `main_category` (
  `category_id` int(11) NOT NULL AUTO_INCREMENT,
  `category_name` varchar(225) NOT NULL,
  PRIMARY KEY (`category_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_category` */

insert  into `main_category`(`category_id`,`category_name`) values 
(1,'Baxter Rhodes');

/*Table structure for table `main_complaint` */

DROP TABLE IF EXISTS `main_complaint`;

CREATE TABLE `main_complaint` (
  `complaint_id` int(11) NOT NULL AUTO_INCREMENT,
  `complaint_des` varchar(225) NOT NULL,
  `reply` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`complaint_id`),
  KEY `main_complaint_user_id_a98bcca8_fk_main_user_user_id` (`user_id`),
  CONSTRAINT `main_complaint_user_id_a98bcca8_fk_main_user_user_id` FOREIGN KEY (`user_id`) REFERENCES `main_user` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_complaint` */

/*Table structure for table `main_login` */

DROP TABLE IF EXISTS `main_login`;

CREATE TABLE `main_login` (
  `login_id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(225) NOT NULL,
  `password` varchar(225) NOT NULL,
  `usertype` varchar(225) NOT NULL,
  PRIMARY KEY (`login_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_login` */

insert  into `main_login`(`login_id`,`username`,`password`,`usertype`) values 
(1,'admin@gmail.com','admin','admin'),
(2,'sam@gmail.com','ss','user');

/*Table structure for table `main_payment` */

DROP TABLE IF EXISTS `main_payment`;

CREATE TABLE `main_payment` (
  `payment_id` int(11) NOT NULL AUTO_INCREMENT,
  `booking_id` varchar(225) NOT NULL,
  `booking_type` varchar(225) NOT NULL,
  `amount` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  PRIMARY KEY (`payment_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_payment` */

insert  into `main_payment`(`payment_id`,`booking_id`,`booking_type`,`amount`,`date`) values 
(1,'1','Booking','197','2023-03-16');

/*Table structure for table `main_profile` */

DROP TABLE IF EXISTS `main_profile`;

CREATE TABLE `main_profile` (
  `profile_id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(225) NOT NULL,
  `place` varchar(225) NOT NULL,
  `phone` varchar(225) NOT NULL,
  `email` varchar(225) NOT NULL,
  PRIMARY KEY (`profile_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_profile` */

/*Table structure for table `main_request_det` */

DROP TABLE IF EXISTS `main_request_det`;

CREATE TABLE `main_request_det` (
  `request_det_id` int(11) NOT NULL AUTO_INCREMENT,
  `image` varchar(100) NOT NULL,
  `caption` varchar(225) NOT NULL,
  `amount` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  `status` varchar(225) NOT NULL,
  `description` varchar(1000) NOT NULL,
  `delivery_date` varchar(225) NOT NULL,
  `frame` varchar(225) NOT NULL,
  `category_id` int(11) NOT NULL,
  `size_det_id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`request_det_id`),
  KEY `main_request_det_category_id_224dc526_fk_main_cate` (`category_id`),
  KEY `main_request_det_size_det_id_ee3269ba_fk_main_size` (`size_det_id`),
  KEY `main_request_det_user_id_4a6acc8b_fk_main_user_user_id` (`user_id`),
  CONSTRAINT `main_request_det_category_id_224dc526_fk_main_cate` FOREIGN KEY (`category_id`) REFERENCES `main_category` (`category_id`),
  CONSTRAINT `main_request_det_size_det_id_ee3269ba_fk_main_size` FOREIGN KEY (`size_det_id`) REFERENCES `main_size_det` (`size_det_id`),
  CONSTRAINT `main_request_det_user_id_4a6acc8b_fk_main_user_user_id` FOREIGN KEY (`user_id`) REFERENCES `main_user` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_request_det` */

/*Table structure for table `main_review` */

DROP TABLE IF EXISTS `main_review`;

CREATE TABLE `main_review` (
  `review_id` int(11) NOT NULL AUTO_INCREMENT,
  `booking_id` varchar(225) NOT NULL,
  `review_type` varchar(225) NOT NULL,
  `rate` varchar(225) NOT NULL,
  `review_des` varchar(225) NOT NULL,
  `date` varchar(225) NOT NULL,
  PRIMARY KEY (`review_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_review` */

insert  into `main_review`(`review_id`,`booking_id`,`review_type`,`rate`,`review_des`,`date`) values 
(2,'1','Booking','4','wow','2023-03-16');

/*Table structure for table `main_size_det` */

DROP TABLE IF EXISTS `main_size_det`;

CREATE TABLE `main_size_det` (
  `size_det_id` int(11) NOT NULL AUTO_INCREMENT,
  `size_details` varchar(225) NOT NULL,
  `amount` varchar(225) NOT NULL,
  PRIMARY KEY (`size_det_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_size_det` */

insert  into `main_size_det`(`size_det_id`,`size_details`,`amount`) values 
(1,'Libero laborum dolor','47');

/*Table structure for table `main_user` */

DROP TABLE IF EXISTS `main_user`;

CREATE TABLE `main_user` (
  `user_id` int(11) NOT NULL AUTO_INCREMENT,
  `fname` varchar(225) NOT NULL,
  `lname` varchar(225) NOT NULL,
  `place` varchar(225) NOT NULL,
  `phone` varchar(225) NOT NULL,
  `email` varchar(225) NOT NULL,
  `pincode` varchar(225) NOT NULL,
  `user_description` varchar(1000) NOT NULL,
  `address` varchar(1000) NOT NULL,
  `login_id` int(11) NOT NULL,
  PRIMARY KEY (`user_id`),
  KEY `main_user_login_id_82508863_fk_main_login_login_id` (`login_id`),
  CONSTRAINT `main_user_login_id_82508863_fk_main_login_login_id` FOREIGN KEY (`login_id`) REFERENCES `main_login` (`login_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_user` */

insert  into `main_user`(`user_id`,`fname`,`lname`,`place`,`phone`,`email`,`pincode`,`user_description`,`address`,`login_id`) values 
(1,'Conan','Morrow','Est non est recusan','92','vewicep@mailinator.com','Nihil eiusmod in ess','0','Veritatis similique ',2);

/*Table structure for table `main_wishlist` */

DROP TABLE IF EXISTS `main_wishlist`;

CREATE TABLE `main_wishlist` (
  `wishlist_id` int(11) NOT NULL AUTO_INCREMENT,
  `arts_id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`wishlist_id`),
  KEY `main_wishlist_arts_id_8359a0e9_fk_main_arts_arts_id` (`arts_id`),
  KEY `main_wishlist_user_id_c5890d9b_fk_main_user_user_id` (`user_id`),
  CONSTRAINT `main_wishlist_arts_id_8359a0e9_fk_main_arts_arts_id` FOREIGN KEY (`arts_id`) REFERENCES `main_arts` (`arts_id`),
  CONSTRAINT `main_wishlist_user_id_c5890d9b_fk_main_user_user_id` FOREIGN KEY (`user_id`) REFERENCES `main_user` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

/*Data for the table `main_wishlist` */

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
