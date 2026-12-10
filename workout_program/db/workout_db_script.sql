-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema workout
-- -----------------------------------------------------
DROP SCHEMA IF EXISTS `workout` ;

-- -----------------------------------------------------
-- Schema workout
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `workout` DEFAULT CHARACTER SET utf8 ;
USE `workout` ;

-- -----------------------------------------------------
-- Table `workout`.`users`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`users` ;

CREATE TABLE IF NOT EXISTS `workout`.`users` (
  `users_id` INT NOT NULL AUTO_INCREMENT,
  `sex` ENUM('Male', 'Female') NOT NULL,
  `username` VARCHAR(25) NOT NULL,
  PRIMARY KEY (`users_id`, `username`),
  UNIQUE INDEX `users_id_UNIQUE` (`users_id` ASC) VISIBLE,
  UNIQUE INDEX `username_UNIQUE` (`username` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `workout`.`routines`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`routines` ;

CREATE TABLE IF NOT EXISTS `workout`.`routines` (
  `routines_id` INT NOT NULL AUTO_INCREMENT,
  `users_id` INT NOT NULL,
  `name` VARCHAR(45) NOT NULL,
  PRIMARY KEY (`routines_id`),
  UNIQUE INDEX `routines_id_UNIQUE` (`routines_id` ASC) VISIBLE,
  INDEX `fk_routines_users1_idx` (`users_id` ASC) VISIBLE,
  UNIQUE INDEX `routine_name_UNIQUE` (`name` ASC) VISIBLE,
  CONSTRAINT `fk_routines_users1`
    FOREIGN KEY (`users_id`)
    REFERENCES `workout`.`users` (`users_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `workout`.`workouts`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`workouts` ;

CREATE TABLE IF NOT EXISTS `workout`.`workouts` (
  `workouts_id` INT NOT NULL AUTO_INCREMENT,
  `routines_id` INT NOT NULL,
  `name` VARCHAR(45) NOT NULL,
  PRIMARY KEY (`workouts_id`),
  UNIQUE INDEX `workouts_id_UNIQUE` (`workouts_id` ASC) VISIBLE,
  INDEX `fk_workouts_routines1_idx` (`routines_id` ASC) VISIBLE,
  CONSTRAINT `fk_workouts_routines1`
    FOREIGN KEY (`routines_id`)
    REFERENCES `workout`.`routines` (`routines_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `workout`.`exercises`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`exercises` ;

CREATE TABLE IF NOT EXISTS `workout`.`exercises` (
  `exercises_id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(25) NOT NULL,
  PRIMARY KEY (`exercises_id`),
  UNIQUE INDEX `exercises_id_UNIQUE` (`exercises_id` ASC) VISIBLE,
  UNIQUE INDEX `name_UNIQUE` (`name` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `workout`.`exercises_in_workout`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`exercises_in_workout` ;

CREATE TABLE IF NOT EXISTS `workout`.`exercises_in_workout` (
  `workouts_id` INT NOT NULL,
  `exercises_id` INT NOT NULL,
  `sets` INT NOT NULL,
  `reps_lower` INT NOT NULL,
  `reps_upper` INT NOT NULL,
  `rir` INT NOT NULL,
  `order` INT NOT NULL,
  PRIMARY KEY (`workouts_id`, `exercises_id`),
  INDEX `fk_workouts_has_exercises_exercises1_idx` (`exercises_id` ASC) VISIBLE,
  INDEX `fk_workouts_has_exercises_workouts1_idx` (`workouts_id` ASC) VISIBLE,
  CONSTRAINT `fk_workouts_has_exercises_workouts1`
    FOREIGN KEY (`workouts_id`)
    REFERENCES `workout`.`workouts` (`workouts_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_workouts_has_exercises_exercises1`
    FOREIGN KEY (`exercises_id`)
    REFERENCES `workout`.`exercises` (`exercises_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `workout`.`exercises_history`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`exercises_history` ;

CREATE TABLE IF NOT EXISTS `workout`.`exercises_history` (
  `users_id` INT NOT NULL,
  `exercises_id` INT NOT NULL,
  `date` DATETIME NOT NULL,
  `weight` DECIMAL(5,1) NOT NULL,
  `set` INT NOT NULL,
  `reps` INT NOT NULL,
  `rir` INT NOT NULL,
  PRIMARY KEY (`users_id`, `exercises_id`),
  INDEX `fk_users_has_exercises_exercises1_idx` (`exercises_id` ASC) VISIBLE,
  INDEX `fk_users_has_exercises_users1_idx` (`users_id` ASC) VISIBLE,
  CONSTRAINT `fk_users_has_exercises_users1`
    FOREIGN KEY (`users_id`)
    REFERENCES `workout`.`users` (`users_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_users_has_exercises_exercises1`
    FOREIGN KEY (`exercises_id`)
    REFERENCES `workout`.`exercises` (`exercises_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `workout`.`muscles`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`muscles` ;

CREATE TABLE IF NOT EXISTS `workout`.`muscles` (
  `muscles_id` INT NOT NULL,
  `name` VARCHAR(25) NOT NULL,
  PRIMARY KEY (`muscles_id`),
  UNIQUE INDEX `muscles_id_UNIQUE` (`muscles_id` ASC) VISIBLE,
  UNIQUE INDEX `name_UNIQUE` (`name` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `workout`.`muscles_in_exercises`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `workout`.`muscles_in_exercises` ;

CREATE TABLE IF NOT EXISTS `workout`.`muscles_in_exercises` (
  `exercises_id` INT NOT NULL,
  `muscles_id` INT NOT NULL,
  `focus` ENUM('Primary', 'Secondary') NOT NULL,
  PRIMARY KEY (`exercises_id`, `muscles_id`),
  INDEX `fk_exercises_has_muscles_muscles1_idx` (`muscles_id` ASC) VISIBLE,
  INDEX `fk_exercises_has_muscles_exercises1_idx` (`exercises_id` ASC) VISIBLE,
  CONSTRAINT `fk_exercises_has_muscles_exercises1`
    FOREIGN KEY (`exercises_id`)
    REFERENCES `workout`.`exercises` (`exercises_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_exercises_has_muscles_muscles1`
    FOREIGN KEY (`muscles_id`)
    REFERENCES `workout`.`muscles` (`muscles_id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
