import { Injectable } from '@nestjs/common';
import { Repository, EntityRepository } from 'typeorm';
import { Film } from '../entities/film.entity';

@EntityRepository(Film)
@Injectable()
export class FilmRepository extends Repository<Film> {
    async getAvailableFilmCount(id: number): Promise<number> {
        try {
            const result = await this.manager.query(
                `SELECT count(*) FROM film f INNER JOIN inventory i ON f.film_id = i.film_id WHERE i.film_id = :id`,
                { id }
            );
            return parseInt(result[0].count);
        } catch (error) {
            throw new Error(`Error getting available film count: ${error.message}`);
        }
    }

    async getAvailableFilms(): Promise<Film[]> {
        try {
            const result = await this.manager.query(
                `SELECT * FROM film f INNER JOIN inventory i ON f.film_id = i.film_id`
            );
            return result.map(row => this.create(row));
        } catch (error) {
            throw new Error(`Error getting available films: ${error.message}`);
        }
    }

    async getAllFilmsByCategory(categoryId: number): Promise<Film[]> {
        try {
            const result = await this.manager.query(
                `SELECT * FROM film f INNER JOIN film_category fc ON f.film_id = fc.film_id INNER JOIN category c ON fc.category_id = c.category_id WHERE c.category_id = :categoryId`,
                { categoryId }
            );
            return result.map(row => this.create(row));
        } catch (error) {
            throw new Error(`Error getting films by category: ${error.message}`);
        }
    }

    async getAllFilmsByActor(actorId: number): Promise<Film[]> {
        try {
            const result = await this.manager.query(
                `SELECT * FROM actor a INNER JOIN film_actor fa ON a.actor_id = fa.actor_id INNER JOIN film f ON fa.film_id = f.film_id WHERE a.actor_id = :actorId`,
                { actorId }
            );
            return result.map(row => this.create(row));
        } catch (error) {
            throw new Error(`Error getting films by actor: ${error.message}`);
        }
    }

    async findByTitle(title: string): Promise<Film[]> {
        try {
            return await this.find({ title });
        } catch (error) {
            throw new Error(`Error finding films by title: ${error.message}`);
        }
    }

    async findByTitleContainingIgnoreCase(title: string): Promise<Film[]> {
        try {
            return await this.createQueryBuilder('film')
                .where('LOWER(film.title) LIKE LOWER(:title)', { title: `%${title}%` })
                .getMany();
        } catch (error) {
            throw new Error(`Error finding films by title containing: ${error.message}`);
        }
    }

    async getFilmByFilmId(id: number): Promise<Film> {
        try {
            return await this.findOne(id);
        } catch (error) {
            throw new Error(`Error getting film by ID: ${error.message}`);
        }
    }
}